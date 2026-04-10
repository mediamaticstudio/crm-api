from django.shortcuts import render
from rest_framework.generics import GenericAPIView
from rest_framework.permissions import IsAuthenticated
from Authentication.models import LoginUser
from django.db.models import Q, Min
from rest_framework.response import Response
from django.utils.timezone import now
from datetime import datetime, timedelta

from configurations.models import Lead ,STATUS_CHOICES

class LeadAnalyticsAPIView(GenericAPIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        # -----------------------
        # 1. DATE FILTERS
        # -----------------------
        today = now().date()
        start_date = request.GET.get("start_date", today)
        end_date = request.GET.get("end_date", today)
        period = request.GET.get("period", "daily")

        start_date = datetime.strptime(str(start_date), "%Y-%m-%d").date()
        end_date = datetime.strptime(str(end_date), "%Y-%m-%d").date()

        # -----------------------
        # -----------------------
        # 2. UTILITIES
        # -----------------------
        def get_grouped_queryset(qs):
            # Representative leads with company
            with_company_reps = (
                qs.exclude(Q(lead_company__isnull=True) | Q(lead_company=""))
                .values('lead_company', 'status', 'assigned_to')
                .annotate(min_id=Min('id'))
                .values_list('min_id', flat=True)
            )
            # Leads without company
            without_company_ids = (
                qs.filter(Q(lead_company__isnull=True) | Q(lead_company=""))
                .values_list('id', flat=True)
            )
            return qs.filter(id__in=list(with_company_reps) + list(without_company_ids))

        # -----------------------
        # -----------------------
        # 3. BASE QUERYSETS (Role Based)
        # -----------------------
        base_qs = Lead.objects.filter(is_active=True)
        role = user.role.name if user.role else None

        if role == "SUPERADMIN":
            user_leads = base_qs
        elif role in ["ADMIN", "SUPERVISOR"]:
            user_leads = base_qs.filter(Q(assigned_to__asc_code=user.asc_code) | Q(asc_code=user.asc_code))
        elif role == "AGENT":
            user_leads = base_qs.filter(assigned_to=user)
        else:
            user_leads = base_qs.none()

        # Make dates timezone-aware for robust filtering
        from django.utils.timezone import make_aware
        import datetime as dt_module
        
        start_datetime = make_aware(dt_module.datetime.combine(start_date, dt_module.time.min))
        end_datetime = make_aware(dt_module.datetime.combine(end_date, dt_module.time.max))

        # Windowed Querysets for Summary (Timezone Safe)
        creation_period_qs = user_leads.filter(created_at__range=(start_datetime, end_datetime))
        activity_period_qs = user_leads.filter(status_updated_at__range=(start_datetime, end_datetime))

        # Base Counts
        total_leads_new = get_grouped_queryset(creation_period_qs).count()
        total_leads_lifetime = get_grouped_queryset(user_leads).count()

        # Windowed Status Buckets (Movement Today)
        total_activity = get_grouped_queryset(activity_period_qs).count()
        total_assigned = get_grouped_queryset(activity_period_qs.filter(status="assigned")).count()
        deal_won = get_grouped_queryset(activity_period_qs.filter(status="deal-won")).count()
        prospect = get_grouped_queryset(activity_period_qs.filter(status="prospect")).count()
        sale_lost = get_grouped_queryset(activity_period_qs.filter(status="sale-lost")).count()

        # Follow-up count based on SCHEDULED date (Task based)
        follow_up = 0
        from django.utils.dateparse import parse_datetime
        for lead in user_leads:
            phones = lead.lead_phones or []
            match_today = False
            for phone in phones:
                f_date_str = phone.get("followup_date")
                status_val = phone.get("status")
                if f_date_str and status_val in ("callback", "followup"):
                    dt = parse_datetime(f_date_str) if isinstance(f_date_str, str) else f_date_str
                    if dt and start_date <= dt.date() <= end_date:
                        match_today = True
                        break
            if match_today:
                follow_up += 1

        # Generic Bucket counts for all other statuses (Windowed)
        bucket_counts = {
            status: get_grouped_queryset(activity_period_qs.filter(status=status)).count()
            for status, _ in STATUS_CHOICES if status != 'unassigned'
        }
        # Explicit override for follow-up
        bucket_counts["followup"] = follow_up

        # -----------------------
        # 6. STATUS TRACKING SUMMARY (Entry counts specifically for the period)
        # -----------------------
        status_tracking_summary = { "prospect": 0, "voicemail": 0, "lead_status": 0, "second_attempt": 0, "voicemail_count": 0 }
        
        for lead in activity_period_qs:
            tracking = lead.status_tracking or {}
            if not isinstance(tracking, dict): continue
            
            # Count historical entries that happened today
            for key in ["prospect", "voicemail", "lead_status"]:
                entries = tracking.get(key, [])
                if isinstance(entries, dict): entries = [entries]
                if not isinstance(entries, list): continue
                for entry in entries:
                    if not isinstance(entry, dict): continue
                    dt_str = entry.get("datetime")
                    if dt_str:
                        p_dt = parse_datetime(dt_str)
                        if p_dt and start_date <= p_dt.date() <= end_date:
                            status_tracking_summary[key] += 1
            
            # Raw counts
            try:
                v_count = tracking.get("voicemail_count", 0)
                status_tracking_summary["voicemail_count"] += int(v_count)
            except: pass
            
            if tracking.get("second-attempt"):
                status_tracking_summary["second_attempt"] += 1

        # -----------------------
        # 7. TREND DATA (Specific Requirements)
        # -----------------------
        trends = []

        if period == "daily":
            days = (end_date - start_date).days + 1
            for i in range(days):
                day = start_date + timedelta(days=i)
                trends.append({
                    "date": day.strftime("%Y-%m-%d"),
                    "count": get_grouped_queryset(activity_period_qs.filter(status_updated_at__date=day)).count()
                })

        elif period == "weekly":
            # Show "1st Week", "2nd Week", etc. in 7-day cycles starting from the 1st
            month = start_date.month
            year = start_date.year
            
            # Start of the month
            import calendar
            curr_start = datetime(year, month, 1).date()
            _, last_day_num = calendar.monthrange(year, month)
            month_end = datetime(year, month, last_day_num).date()
            
            week_num = 1
            while curr_start <= month_end:
                curr_end = curr_start + timedelta(days=6)
                if curr_end > month_end:
                    curr_end = month_end
                
                count_qs = user_leads.filter(
                    status_updated_at__date__range=[curr_start, curr_end],
                    is_active=True
                )
                
                def get_ordinal(n):
                    if 11 <= (n % 100) <= 13: return "th"
                    return {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")

                trends.append({
                    "date": f"{week_num}{get_ordinal(week_num)} Week",
                    "count": get_grouped_queryset(count_qs).count()
                })
                
                curr_start = curr_start + timedelta(days=7)
                week_num += 1

        elif period == "yearly":
            # Show years from 2025 to current year
            this_year = now().year
            for y in range(2025, this_year + 1):
                count_qs = user_leads.filter(
                    status_updated_at__year=y,
                    is_active=True
                )
                trends.append({
                    "date": str(y),
                    "count": get_grouped_queryset(count_qs).count()
                })

        # -----------------------
        # 8. RESPONSE
        # -----------------------
        return Response({
            "status": "success",
            "message": "Data fetched successfully",
            "data": {
                "filters": {
                    "start_date": str(start_date),
                    "end_date": str(end_date),
                    "period": period
                },
                "summary": {
                    "total_leads": total_leads_new,
                    "total_leads_lifetime": total_leads_lifetime,
                    "total_activity": total_activity,
                    "total_assigned": total_assigned,
                    "deal_won": deal_won,
                    "follow_up": follow_up,
                    "prospect": prospect,
                    "sale_lost": sale_lost
                },
                "bucket_counts": bucket_counts,
                "status_tracking_summary": status_tracking_summary,
                "trends": trends
            }
        })


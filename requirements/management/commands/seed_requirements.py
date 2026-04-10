from django.core.management.base import BaseCommand
from requirements.models import ServiceArea, Question

class Command(BaseCommand):
    help = 'Seed initial requirement form services and questions'

    def handle(self, *args, **options):
        # Clear existing to prevent duplicates
        ServiceArea.objects.all().delete()
        
        # Helper to seed a service
        def seed_service(name, sections_data):
            service, _ = ServiceArea.objects.get_or_create(name=name)
            service.questions.all().delete()
            questions = []
            order = 1
            for section_title, questions_list in sections_data.items():
                for q_data in questions_list:
                    questions.append(Question(
                        service=service,
                        section=section_title,
                        label=q_data['title'],
                        answer_type=q_data['type'],
                        options=q_data.get('options'),
                        is_required=q_data.get('required', False),
                        order=order
                    ))
                    order += 1
            Question.objects.bulk_create(questions)
            self.stdout.write(f"Seeded {name}")

        # 0. Global Business Requirements
        seed_service("Business Requirements", {
            "Business Requirements Details": [
                {"title": "Company / Business Name", "type": "text", "required": True},
                {"title": "Contact Person Name", "type": "text", "required": True},
                {"title": "Email Address", "type": "text", "required": True},
                {"title": "Phone Number", "type": "text", "required": True},
                {"title": "Business Description (What does your company do?)", "type": "textarea", "required": True},
                {"title": "Target Audience (Who are your customers?)", "type": "textarea", "required": True},
                {"title": "Target Locations (City/Country)", "type": "textarea"}
            ]
        })

        # 1. Website Development
        seed_service("Website Development", {
            " Section 1: Website Project Details": [
                {"title": "Purpose of Website", "type": "dropdown", "options": ["Lead Generation", "E-commerce", "Portfolio", "Informational", "Other"]},
                {"title": "Competitor Websites (if any)", "type": "textarea"},
                {"title": "Project Deadline", "type": "text"}
            ],
            " Section 2: Content Requirements": [
                {"title": "Do you have content ready?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Pages Required (Checkbox)", "type": "checkbox", "options": ["Home", "About Us", "Services", "Products", "Blog", "Contact", "Other"]},
                {"title": "Will you provide images/videos?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Need content writing services?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Any specific content instructions (Paragraph)", "type": "textarea"}
            ],
            " Section 3: Design Requirements": [
                {"title": "Do you have a preferred color theme?", "type": "text"},
                {"title": "Any reference websites (links)", "type": "textarea"},
                {"title": "Preferred style", "type": "radio", "options": ["Modern", "Minimal", "Corporate", "Creative"]},
                {"title": "Logo availability", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Need logo design?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Any specific design instructions", "type": "textarea"}
            ],
            " Section 4: Functional Requirements": [
                {"title": "Required Features (Checkbox)", "type": "checkbox", "options": ["Contact Form", "Login/Signup", "Payment Gateway", "Booking System", "Chat Integration", "Admin Panel", "Other"]},
                {"title": "Social Media Integration", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Newsletter Subscription", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Multi-language support needed?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Any custom functionality (Paragraph)", "type": "textarea"}
            ],
            " Section 5: Technical Requirements": [
                {"title": "Domain Name Available?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Hosting Available?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Preferred Technology (if any)", "type": "dropdown", "options": ["WordPress", "React / Next.js", "Laravel", "Not Sure"]},
                {"title": "SEO Required?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Analytics Integration (Google Analytics etc.)", "type": "radio", "options": ["Yes", "No"]}
            ],
            " Section 6: Deployment & Maintenance": [
                {"title": "Do you need website maintenance?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Frequency", "type": "dropdown", "options": ["Monthly", "Yearly"]},
                {"title": "Need training to manage website?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Budget Range", "type": "text"},
                {"title": "Additional Notes / Requirements", "type": "textarea"}
            ]
        })

        # 2. SEO (Search Engine Optimization)
        seed_service("SEO", {
            "Website Details": [
                {"title": "Website URL", "type": "text", "required": True}
            ],
            "Current SEO Status": [
                {"title": "Have you done SEO before?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Do you have access to Google Analytics?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Do you have access to Google Search Console?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Current SEO Challenges", "type": "textarea"}
            ],
            "SEO Goals": [
                {
                    "title": "What are your main SEO goals?",
                    "type": "checkbox",
                    "options": ["Increase Website Traffic", "Generate Leads", "Improve Keyword Rankings", "Increase Sales", "Brand Awareness"]
                },
                {"title": "Primary Keywords (if known)", "type": "textarea"},
                {"title": "Competitor Websites", "type": "textarea"},
                {"title": "Target Timeline", "type": "dropdown", "options": ["1-3 Months", "3-6 Months", "6-12 Months"]}
            ],
            "On-Page SEO Requirements": [
                {"title": "Do you need keyword research?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Need content optimization?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Need meta tags optimization?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Need blog/content creation?", "type": "radio", "options": ["Yes", "No"]}
            ],
            "Technical SEO": [
                {"title": "Is your website mobile-friendly?", "type": "radio", "options": ["Yes", "No", "Not Sure"]},
                {"title": "Website loading speed", "type": "radio", "options": ["Fast", "Average", "Slow", "Not Sure"]},
                {"title": "Do you have an SSL certificate (HTTPS)?", "type": "radio", "options": ["Yes", "No", "Not Sure"]},
                {"title": "Do you need technical SEO audit?", "type": "radio", "options": ["Yes", "No"]}
            ],
            "Off-Page SEO": [
                {"title": "Do you need backlink building?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Do you need local SEO (Google My Business)?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Social media integration needed?", "type": "radio", "options": ["Yes", "No"]}
            ],
            "Budget & Timeline": [
                {"title": "Monthly SEO Budget", "type": "text"},
                {"title": "Project Start Date", "type": "text"},
                {"title": "Project Duration", "type": "dropdown", "options": ["3 Months", "6 Months", "12 Months"]},
                {"title": "Additional Notes / Requirements", "type": "textarea"}
            ]
        })

        # 3. SMO (Social Media Optimization)
        seed_service("SMO", {
            "Current Social Media Presence": [
                {
                    "title": "Which platforms are you currently using?",
                    "type": "checkbox",
                    "options": ["Facebook", "Instagram", "LinkedIn", "Twitter (X)", "YouTube", "Other"]
                },
                {"title": "Social Media Profile Links", "type": "textarea"},
                {"title": "Do you actively post content?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Do you run paid ads?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Current Challenges", "type": "textarea"}
            ],
            "SMO Goals": [
                {
                    "title": "What are your main goals?",
                    "type": "checkbox",
                    "options": ["Increase Followers", "Increase Engagement", "Generate Leads", "Brand Awareness", "Website Traffic"]
                },
                {"title": "Target Timeline", "type": "dropdown", "options": ["1-3 Months", "3-6 Months", "6-12 Months"]},
                {"title": "Competitor Social Media Links", "type": "textarea"}
            ],
            "Content Strategy": [
                {
                    "title": "Content Types Required",
                    "type": "checkbox",
                    "options": ["Image Posts", "Reels / Short Videos", "Stories", "Carousels", "Blog Promotion", "Infographics"]
                },
                {"title": "Do you need content creation?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Do you have brand guidelines?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Preferred Posting Frequency", "type": "textarea"}
            ],
            "Platform Management": [
                {
                    "title": "Platforms to manage",
                    "type": "checkbox",
                    "options": ["Facebook", "Instagram", "LinkedIn", "Twitter (X)", "YouTube"]
                },
                {"title": "Need community management (reply to comments/messages)?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Need influencer marketing?", "type": "radio", "options": ["Yes", "No"]}
            ],
            "Advertising (Optional)": [
                {"title": "Do you want paid social media ads?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Monthly Ad Budget", "type": "text"},
                {
                    "title": "Ad Platforms",
                    "type": "checkbox",
                    "options": ["Facebook Ads", "Instagram Ads", "LinkedIn Ads", "YouTube Ads"]
                }
            ],
            "Reporting & Budget": [
                {"title": "Reporting Frequency", "type": "dropdown", "options": ["Weekly", "Monthly"]},
                {"title": "Monthly SMO Budget", "type": "text"},
                {"title": "Project Start Date", "type": "text"},
                {"title": "Additional Notes / Requirements", "type": "textarea"}
            ]
        })

        # 3. Designing Services
        seed_service("Designing", {
            "Project Details": [
                {"title": "Company / Brand Name", "type": "text", "required": True},
                {"title": "Type of Design Required", "type": "checkbox", "options": ["Logo", "Social Media", "UI Design", "Flyer", "Business Card"]},
                {"title": "Preferred Style", "type": "checkbox", "options": ["Modern", "Minimal", "Luxury", "Playful"]},
                {"title": "Any Specific Design Instructions", "type": "textarea"}
            ]
        })

        # 4. Brand Management (The Bundle Form)
        seed_service("Brand Management", {
            "Services Selection": [
                {
                    "title": "Services Required",
                    "type": "checkbox",
                    "options": ["Content Management", "Digital Marketing", "Website Development", "Designing", "Web Hosting", "Animation"]
                }
            ],
            "Business Goals": [
                {"title": "Current Brand Challenges", "type": "textarea"},
                {
                    "title": "Primary Business Goals",
                    "type": "checkbox",
                    "options": ["Increase Website Traffic", "Generate Leads", "Improve Brand Awareness", "Increase Sales", "Social Media Growth", "Content Engagement"]
                },
                {"title": "Project Timeline", "type": "dropdown", "options": ["1-3 Months", "3-6 Months", "6-12 Months"]}
            ],
            "Content Management": [
                {
                    "title": "Type of Content Required",
                    "type": "checkbox",
                    "options": ["Website Content", "Blog Articles", "Social Media Content", "Product Descriptions", "Email Marketing", "Ad Copy"]
                },
                {"title": "Need content strategy?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Content Frequency", "type": "dropdown", "options": ["Daily", "Weekly", "Monthly"]},
                {"title": "Preferred Content Tone", "type": "radio", "options": ["Professional", "Casual", "Friendly", "Persuasive"]},
                {"title": "Language", "type": "radio", "options": ["English", "Tamil", "Hindi", "Other"]}
            ],
            "Digital Marketing": [
                {
                    "title": "Marketing Channels Required",
                    "type": "checkbox",
                    "options": ["SEO", "Social Media Marketing", "Google Ads", "Email Marketing", "Influencer Marketing"]
                },
                {"title": "Do you run ads currently?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Monthly Marketing Budget", "type": "text"},
                {"title": "Target Platforms", "type": "checkbox", "options": ["Google", "Facebook", "Instagram", "LinkedIn", "YouTube"]},
                {"title": "Key Marketing Goals", "type": "textarea"}
            ],
            "Website Development": [
                {"title": "Do you have a website?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Website URL", "type": "text"},
                {"title": "Website Type", "type": "dropdown", "options": ["Business", "E-commerce", "Portfolio", "Web Application"]},
                {
                    "title": "Required Features",
                    "type": "checkbox",
                    "options": ["Contact Form", "Payment Gateway", "Admin Panel", "Booking System", "Chat Integration"]
                },
                {"title": "Need SEO?", "type": "radio", "options": ["Yes", "No"]}
            ],
            "Designing": [
                {
                    "title": "Design Requirements",
                    "type": "checkbox",
                    "options": ["Logo Design", "Social Media Creatives", "UI/UX Design", "Brand Kit", "Marketing Materials"]
                },
                {"title": "Preferred Style", "type": "checkbox", "options": ["Modern", "Minimal", "Corporate", "Creative"]},
                {"title": "Do you have brand guidelines?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Design Instructions", "type": "textarea"}
            ],
            "Web Hosting": [
                {"title": "Do you have a domain?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Preferred Hosting Type", "type": "dropdown", "options": ["Shared", "VPS", "Dedicated", "Cloud"]},
                {"title": "Expected Traffic", "type": "dropdown", "options": ["Low", "Medium", "High"]},
                {"title": "Need SSL?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Need backups?", "type": "radio", "options": ["Yes", "No"]}
            ],
            "Animation": [
                {
                    "title": "Type of Animation",
                    "type": "checkbox",
                    "options": ["2D", "3D", "Motion Graphics", "Explainer Video"]
                },
                {"title": "Duration", "type": "dropdown", "options": ["<30s", "30-60s", "1-2m", "2m+"]},
                {"title": "Need voice-over?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Script / Reference", "type": "textarea"}
            ],
            "Budget & Timeline": [
                {"title": "Overall Budget Range", "type": "text"},
                {"title": "Project Start Date", "type": "text"},
                {"title": "Additional Notes", "type": "textarea"}
            ]
        })

        # 5. Content Management
        seed_service("Content Management", {
            "Content Requirements": [
                {
                    "title": "Type of Content Required",
                    "type": "checkbox",
                    "options": [
                        "Website Content", "Blog Articles", "Social Media Content", 
                        "Product Descriptions", "Email Marketing Content", "Ad Copy", "Other"
                    ]
                },
                {"title": "Do you need content strategy planning?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Do you need content writing?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Do you need content editing/proofreading?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Content Goals (SEO, engagement, sales, etc.)", "type": "textarea"}
            ],
            "Target Audience & Platform": [
                {"title": "Target Audience", "type": "textarea"},
                {
                    "title": "Platforms",
                    "type": "checkbox",
                    "options": ["Website", "Blog", "Instagram", "Facebook", "LinkedIn", "YouTube", "Email"]
                },
                {"title": "Target Locations (City/Country)", "type": "textarea"}
            ],
            "Content Details": [
                {"title": "Content Frequency", "type": "dropdown", "options": ["Daily", "Weekly", "Monthly"]},
                {"title": "Number of contents per month", "type": "text"},
                {
                    "title": "Preferred Content Tone",
                    "type": "radio",
                    "options": ["Professional", "Casual", "Friendly", "Persuasive", "Technical"]
                },
                {"title": "Language", "type": "radio", "options": ["English", "Tamil", "Hindi", "Other"]},
                {"title": "Keywords / Topics (if any)", "type": "textarea"}
            ],
            "SEO & Optimization": [
                {"title": "Do you need SEO-optimized content?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Do you need keyword research?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Do you need plagiarism-free guarantee?", "type": "radio", "options": ["Yes", "No"]}
            ],
            "Assets & References": [
                {"title": "Will you provide content references/materials?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Reference Links / Documents", "type": "textarea"},
                {"title": "Need images/graphics with content?", "type": "radio", "options": ["Yes", "No"]}
            ],
            "Approval & Workflow": [
                {"title": "Approval process", "type": "radio", "options": ["Single Approval", "Multiple Approvals"]},
                {"title": "Revision rounds required", "type": "radio", "options": ["1-2", "3-5", "Unlimited"]}
            ],
            "Budget & Timeline": [
                {"title": "Budget Range", "type": "text"},
                {"title": "Project Start Date", "type": "text"},
                {"title": "Project Duration", "type": "dropdown", "options": ["1 Month", "3 Months", "6 Months", "12 Months"]},
                {"title": "Additional Notes / Requirements", "type": "textarea"}
            ]
        })

        # 6. Web Hosting
        seed_service("Web Hosting", {
            "Hosting Needs": [
                    {"title": "Website Domain Name", "type": "text", "required": True},
                    
                    {
                        "title": "Do you already have a domain?",
                        "type": "radio",
                        "options": ["Yes", "No"]
                    },
                    {
                        "title": "Is your website already live?",
                        "type": "radio",
                        "options": ["Yes", "No"]
                    },
                    {
                        "title": "Type of Website",
                        "type": "dropdown",
                        "options": [
                            "Business Website",
                            "E-commerce",
                            "Portfolio",
                            "Blog",
                            "Web Application"
                        ]
                    },

                    {
                        "title": "Preferred Hosting Type",
                        "type": "dropdown",
                        "options": [
                            "Shared Hosting",
                            "VPS (Virtual Private Server)",
                            "Dedicated Server",
                            "Cloud Hosting",
                            "Not Sure"
                        ]
                    },
                    {
                        "title": "Expected Monthly Traffic",
                        "type": "dropdown",
                        "options": [
                            "Less than 1,000 visitors",
                            "1,000 - 10,000 visitors",
                            "10,000 - 50,000 visitors",
                            "50,000+ visitors"
                        ]
                    },
                    {
                        "title": "Storage Requirement",
                        "type": "dropdown",
                        "options": [
                            "Less than 5 GB",
                            "5 - 20 GB",
                            "20 - 50 GB",
                            "50+ GB"
                        ]
                    },
                    {
                        "title": "Bandwidth Requirement",
                        "type": "dropdown",
                        "options": ["Low", "Medium", "High", "Not Sure"]
                    },

                    {
                        "title": "Technology Stack",
                        "type": "checkbox",
                        "options": [
                            "PHP",
                            "Laravel",
                            "WordPress",
                            "React / Next.js",
                            "Node.js",
                            "Python / Django"
                        ]
                    },
                    {
                        "title": "Database Required",
                        "type": "dropdown",
                        "options": ["MySQL", "PostgreSQL", "MongoDB", "Not Sure"]
                    },

                    {
                        "title": "Need Email Hosting?",
                        "type": "radio",
                        "options": ["Yes", "No"]
                    },
                    {
                        "title": "Need SSL Certificate?",
                        "type": "radio",
                        "options": ["Yes", "No"]
                    },

                    {
                        "title": "Need regular backups?",
                        "type": "radio",
                        "options": ["Yes", "No"]
                    },
                    {
                        "title": "Backup Frequency",
                        "type": "dropdown",
                        "options": ["Daily", "Weekly", "Monthly"]
                    },
                    {
                        "title": "Need firewall/security protection?",
                        "type": "radio",
                        "options": ["Yes", "No"]
                    },

                    {
                        "title": "Need technical support?",
                        "type": "dropdown",
                        "options": ["24/7 Support", "Business Hours Only", "No"]
                    },
                    {
                        "title": "Need server maintenance?",
                        "type": "radio",
                        "options": ["Yes", "No"]
                    },

                    {"title": "Monthly Hosting Budget", "type": "text"},
                    {"title": "Project Start Date", "type": "text"},
                    {
                        "title": "Hosting Duration",
                        "type": "dropdown",
                        "options": ["1 Year", "2 Years", "3 Years"]
                    },
                    {"title": "Additional Notes", "type": "textarea"}
                ]
        })

        # 7. Animation Services
        seed_service("Animation", {
            "Animation Details": [
                {"title": "Type of Animation", "type": "checkbox", "options": ["2D", "3D", "Motion Graphics", "Explainer Video"]},
                {"title": "Animation Duration", "type": "radio", "options": ["<30s", "30-60s", "1-2m", "2m+"]},
                {"title": "Need Voice-over?", "type": "radio", "options": ["Yes", "No"]},
                {"title": "Script/Reference Links", "type": "textarea"}
            ]
        })

        self.stdout.write(self.style.SUCCESS("Successfully seeded comprehensive requirement forms!"))

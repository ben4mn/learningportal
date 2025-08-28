import random
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from .. import models
from .. import crud
from .. import schemas

def seed_database(db: Session):
    
    courses_data = [
        {
            "title": "Prompt Engineering with LangChain",
            "description": "Building AI pipelines, chaining prompts, orchestrating LLM applications",
            "url": "https://www.linkedin.com/learning/prompt-engineering-with-langchain",
            "duration_hours": 2.5,
            "difficulty": models.DifficultyEnum.ADVANCED,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.DEVELOPER]
        },
        {
            "title": "Agentic AI: Building Data-First AI Agents",
            "description": "Moving beyond single endpoints to build sophisticated AI systems",
            "url": "https://www.linkedin.com/learning/agentic-ai-building-data-first-ai-agents",
            "duration_hours": 3.0,
            "difficulty": models.DifficultyEnum.ADVANCED,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.DEVELOPER]
        },
        {
            "title": "Introduction to AI Orchestration with LangChain and LlamaIndex",
            "description": "Framework fundamentals for AI application development",
            "url": "https://www.linkedin.com/learning/search?keywords=AI%20Orchestration%20LangChain%20LlamaIndex",
            "duration_hours": 2.0,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.DEVELOPER]
        },
        {
            "title": "GPT-4 Foundations: Building AI-Powered Apps",
            "description": "Practical application development with LLMs",
            "url": "https://www.linkedin.com/learning/search?keywords=GPT-4%20Foundations",
            "duration_hours": 2.5,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.DEVELOPER]
        },
        {
            "title": "AI Essentials for Project Managers",
            "description": "Core AI concepts for PM work",
            "url": "https://www.linkedin.com/learning/paths/ai-essentials-for-project-managers",
            "duration_hours": 4.0,
            "difficulty": models.DifficultyEnum.BEGINNER,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.PM]
        },
        {
            "title": "Leveraging Generative AI for Project Management",
            "description": "Practical AI applications across project lifecycle",
            "url": "https://www.linkedin.com/learning/leveraging-generative-ai-for-project-management",
            "duration_hours": 1.5,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.PM]
        },
        {
            "title": "AI-Driven Project Management: Techniques and Insights",
            "description": "Advanced AI integration in PM workflows",
            "url": "https://www.linkedin.com/learning/ai-driven-project-management-techniques-and-insights-with-ricardo-vargas",
            "duration_hours": 2.0,
            "difficulty": models.DifficultyEnum.ADVANCED,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.PM]
        },
        {
            "title": "The AI-Driven Project Manager: 10x Your Productivity",
            "description": "Productivity enhancement with ChatGPT and other tools",
            "url": "https://www.linkedin.com/learning/the-ai-driven-project-manager-10x-your-productivity-with-generative-ai",
            "duration_hours": 1.8,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.PM]
        },
        {
            "title": "Generative AI for Business Analysts",
            "description": "Leveraging AI for requirements, analysis, and insights",
            "url": "https://www.linkedin.com/learning/generative-ai-for-business-analysts",
            "duration_hours": 1.5,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.BA]
        },
        {
            "title": "Business Analysis Foundations",
            "description": "Core BA skills with AI enhancement",
            "url": "https://www.linkedin.com/learning/search?keywords=Business%20Analysis%20Foundations",
            "duration_hours": 3.0,
            "difficulty": models.DifficultyEnum.BEGINNER,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.BA]
        },
        {
            "title": "Excel for Business Analysts",
            "description": "Data analysis with AI assistance",
            "url": "https://www.linkedin.com/learning/search?keywords=Excel%20Business%20Analysts",
            "duration_hours": 2.5,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.BA, models.PersonaEnum.DATA_ANALYST]
        },
        {
            "title": "Complete Guide to Generative AI for Data Analysis and Data Science",
            "description": "Comprehensive AI integration in data work",
            "url": "https://www.linkedin.com/learning/search?keywords=Generative%20AI%20Data%20Analysis",
            "duration_hours": 4.0,
            "difficulty": models.DifficultyEnum.ADVANCED,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.DATA_ANALYST]
        },
        {
            "title": "Career Essentials in Generative AI",
            "description": "Foundational skills for data professionals",
            "url": "https://www.linkedin.com/learning/paths/career-essentials-in-generative-ai-by-microsoft-and-linkedin",
            "duration_hours": 5.0,
            "difficulty": models.DifficultyEnum.BEGINNER,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.DATA_ANALYST, models.PersonaEnum.DEVELOPER, models.PersonaEnum.PM, models.PersonaEnum.BA]
        },
        {
            "title": "Power BI with AI Integration",
            "description": "Visualization with AI enhancement",
            "url": "https://www.linkedin.com/learning/topics/power-bi",
            "duration_hours": 3.5,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.DATA_ANALYST, models.PersonaEnum.BA]
        },
        {
            "title": "Generative AI for Product Managers",
            "description": "Using ChatGPT across product lifecycle",
            "url": "https://www.linkedin.com/learning/generative-ai-for-product-managers",
            "duration_hours": 1.5,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.PRODUCT_MANAGER]
        },
        {
            "title": "AI for Managers by Microsoft and LinkedIn",
            "description": "Strategic AI implementation",
            "url": "https://www.linkedin.com/learning/paths/ai-for-managers-by-microsoft-and-linkedin",
            "duration_hours": 4.0,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.PRODUCT_MANAGER, models.PersonaEnum.PM]
        },
        {
            "title": "Build Your Own GPTs",
            "description": "Creating custom AI tools for product needs",
            "url": "https://www.linkedin.com/learning/search?keywords=Build%20Your%20Own%20GPTs",
            "duration_hours": 2.0,
            "difficulty": models.DifficultyEnum.ADVANCED,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.PRODUCT_MANAGER, models.PersonaEnum.DEVELOPER]
        },
        {
            "title": "Generative AI in HR",
            "description": "Transforming HR departments with AI",
            "url": "https://www.linkedin.com/learning/generative-ai-in-hr",
            "duration_hours": 1.5,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.HR]
        },
        {
            "title": "Generative AI, Recruiting, and Talent Acquisition",
            "description": "AI-powered recruiting strategies",
            "url": "https://www.linkedin.com/learning/generative-ai-recruiting-and-talent-acquisition",
            "duration_hours": 2.0,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.HR]
        },
        {
            "title": "Generative AI for Recruiting Professional Certificate",
            "description": "Comprehensive recruiting with AI",
            "url": "https://www.linkedin.com/learning/paths/generative-ai-for-recruiting-professional-certificate-by-linkedin-learning",
            "duration_hours": 6.0,
            "difficulty": models.DifficultyEnum.ADVANCED,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.HR]
        },
        {
            "title": "Generative AI for Sales and Services Professionals",
            "description": "Customer interactions and sales optimization",
            "url": "https://www.linkedin.com/learning/generative-ai-for-sales-and-services-professionals",
            "duration_hours": 1.5,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.SALES]
        },
        {
            "title": "Generative AI for Sales with Microsoft 365 Copilot",
            "description": "Practical Copilot integration",
            "url": "https://www.linkedin.com/learning/paths/generative-ai-for-sales-with-microsoft-365-copilot-professional-certificate",
            "duration_hours": 5.0,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.SALES]
        },
        {
            "title": "Generative AI for Digital Marketers",
            "description": "AI tools for creative workflows",
            "url": "https://www.linkedin.com/learning/generative-ai-for-digital-marketers",
            "duration_hours": 1.8,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.MARKETING]
        },
        {
            "title": "Build Your Generative AI Plan for Marketing Success",
            "description": "Strategic AI implementation",
            "url": "https://www.linkedin.com/learning/build-your-generative-ai-plan-for-marketing-success",
            "duration_hours": 1.5,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.MARKETING]
        },
        {
            "title": "Generative AI for Marketing with Microsoft 365 Copilot",
            "description": "Copilot for marketing teams",
            "url": "https://www.linkedin.com/learning/paths/generative-ai-for-marketing-with-microsoft-365-copilot-professional-certificate",
            "duration_hours": 5.0,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.MARKETING]
        },
        {
            "title": "Supply Chain Foundations: Analytics",
            "description": "AI-enhanced supply chain analytics",
            "url": "https://www.linkedin.com/learning/supply-chain-foundations-analytics",
            "duration_hours": 2.0,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.OPERATIONS]
        },
        {
            "title": "Supply Chain and Operations Management Tips",
            "description": "Process optimization with AI",
            "url": "https://www.linkedin.com/learning/supply-chain-and-operations-management-tips",
            "duration_hours": 1.5,
            "difficulty": models.DifficultyEnum.BEGINNER,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.OPERATIONS]
        },
        {
            "title": "Leveraging AI for Governance, Risk and Compliance",
            "description": "GRC with AI integration",
            "url": "https://www.linkedin.com/learning/leveraging-ai-for-governance-risk-and-compliance",
            "duration_hours": 2.0,
            "difficulty": models.DifficultyEnum.ADVANCED,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.FINANCE, models.PersonaEnum.LEGAL]
        },
        {
            "title": "Introduction to Auditing AI Systems",
            "description": "Bias detection and compliance",
            "url": "https://www.linkedin.com/learning/introduction-to-auditing-ai-systems",
            "duration_hours": 2.5,
            "difficulty": models.DifficultyEnum.ADVANCED,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": [models.PersonaEnum.FINANCE, models.PersonaEnum.LEGAL]
        },
        {
            "title": "Generative AI: Introduction to Large Language Models",
            "description": "Technical and non-technical overview of LLMs",
            "url": "https://www.linkedin.com/learning/generative-ai-introduction-to-large-language-models",
            "duration_hours": 1.5,
            "difficulty": models.DifficultyEnum.BEGINNER,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": list(models.PersonaEnum)
        },
        {
            "title": "Develop Your Prompt Engineering Skills",
            "description": "Master the art of prompt engineering for all roles",
            "url": "https://www.linkedin.com/learning/paths/develop-your-prompt-engineering-skills",
            "duration_hours": 3.0,
            "difficulty": models.DifficultyEnum.INTERMEDIATE,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": list(models.PersonaEnum)
        },
        {
            "title": "What Is Generative AI?",
            "description": "Beginners guide across all functions",
            "url": "https://www.linkedin.com/learning/what-is-generative-ai",
            "duration_hours": 1.0,
            "difficulty": models.DifficultyEnum.BEGINNER,
            "platform": models.PlatformEnum.LINKEDIN_LEARNING,
            "personas": list(models.PersonaEnum)
        }
    ]
    
    demo_users_data = [
        {"email": "john.developer@company.com", "full_name": "John Smith", "persona": models.PersonaEnum.DEVELOPER, "department": "Engineering"},
        {"email": "sarah.developer@company.com", "full_name": "Sarah Johnson", "persona": models.PersonaEnum.DEVELOPER, "department": "Engineering"},
        {"email": "mike.developer@company.com", "full_name": "Mike Chen", "persona": models.PersonaEnum.DEVELOPER, "department": "Engineering"},
        {"email": "lisa.developer@company.com", "full_name": "Lisa Wang", "persona": models.PersonaEnum.DEVELOPER, "department": "Engineering"},
        {"email": "david.pm@company.com", "full_name": "David Brown", "persona": models.PersonaEnum.PM, "department": "Product"},
        {"email": "emily.pm@company.com", "full_name": "Emily Davis", "persona": models.PersonaEnum.PM, "department": "Product"},
        {"email": "james.pm@company.com", "full_name": "James Wilson", "persona": models.PersonaEnum.PM, "department": "Product"},
        {"email": "anna.ba@company.com", "full_name": "Anna Martinez", "persona": models.PersonaEnum.BA, "department": "Business"},
        {"email": "robert.ba@company.com", "full_name": "Robert Garcia", "persona": models.PersonaEnum.BA, "department": "Business"},
        {"email": "maria.ba@company.com", "full_name": "Maria Rodriguez", "persona": models.PersonaEnum.BA, "department": "Business"},
        {"email": "tom.data@company.com", "full_name": "Tom Anderson", "persona": models.PersonaEnum.DATA_ANALYST, "department": "Analytics"},
        {"email": "nancy.data@company.com", "full_name": "Nancy Taylor", "persona": models.PersonaEnum.DATA_ANALYST, "department": "Analytics"},
        {"email": "kevin.product@company.com", "full_name": "Kevin Lee", "persona": models.PersonaEnum.PRODUCT_MANAGER, "department": "Product"},
        {"email": "susan.product@company.com", "full_name": "Susan Miller", "persona": models.PersonaEnum.PRODUCT_MANAGER, "department": "Product"},
        {"email": "jennifer.hr@company.com", "full_name": "Jennifer Moore", "persona": models.PersonaEnum.HR, "department": "Human Resources"},
        {"email": "daniel.hr@company.com", "full_name": "Daniel Jackson", "persona": models.PersonaEnum.HR, "department": "Human Resources"},
        {"email": "chris.sales@company.com", "full_name": "Chris White", "persona": models.PersonaEnum.SALES, "department": "Sales"},
        {"email": "patricia.sales@company.com", "full_name": "Patricia Harris", "persona": models.PersonaEnum.SALES, "department": "Sales"},
        {"email": "mark.marketing@company.com", "full_name": "Mark Thompson", "persona": models.PersonaEnum.MARKETING, "department": "Marketing"},
        {"email": "linda.ops@company.com", "full_name": "Linda Clark", "persona": models.PersonaEnum.OPERATIONS, "department": "Operations"}
    ]
    
    admin_user = crud.get_user_by_email(db, "admin@company.com")
    if not admin_user:
        admin_user = crud.create_user(
            db,
            schemas.UserCreate(
                email="admin@company.com",
                full_name="System Administrator",
                is_admin=True
            )
        )
    
    created_users = [admin_user]
    for user_data in demo_users_data:
        existing = crud.get_user_by_email(db, user_data["email"])
        if not existing:
            user = crud.create_user(db, schemas.UserCreate(**user_data))
            created_users.append(user)
        else:
            # Update existing user with persona and department if not already set
            if not existing.persona:
                existing.persona = user_data["persona"]
            if not existing.department:
                existing.department = user_data["department"]
            db.commit()
            db.refresh(existing)
            created_users.append(existing)
    
    created_courses = []
    for course_data in courses_data:
        personas = course_data.pop("personas")
        existing = db.query(models.Course).filter(
            models.Course.title == course_data["title"]
        ).first()
        if not existing:
            course = crud.create_course(
                db,
                schemas.CourseCreate(personas=personas, **course_data),
                user_id=admin_user.id
            )
            created_courses.append(course)
        else:
            created_courses.append(existing)
    
    # Load personas for all courses
    for course in created_courses:
        course_personas = db.query(models.persona_courses.c.persona).filter(
            models.persona_courses.c.course_id == course.id
        ).all()
        course.personas = [persona[0] for persona in course_personas]
    
    for user in created_users[1:]:
        if user.persona:
            relevant_courses = [c for c in created_courses if any(p == user.persona for p in c.personas)]
            num_completions = random.randint(2, min(8, len(relevant_courses)))
            completed_courses = random.sample(relevant_courses, num_completions)
            
            for course in completed_courses:
                existing_completion = db.query(models.UserCourseCompletion).filter(
                    models.UserCourseCompletion.user_id == user.id,
                    models.UserCourseCompletion.course_id == course.id
                ).first()
                
                if not existing_completion:
                    days_ago = random.randint(1, 90)
                    completion = models.UserCourseCompletion(
                        user_id=user.id,
                        course_id=course.id,
                        completed_at=datetime.utcnow() - timedelta(days=days_ago),
                        found_useful=random.choice([True, True, True, False]),
                        time_to_apply=random.choice(list(models.TimeToApplyEnum))
                    )
                    db.add(completion)
        
        votes_to_use = random.randint(0, 10)
        user.votes_remaining = 10 - votes_to_use
        
        if votes_to_use > 0:
            voted_courses = random.sample(created_courses, min(votes_to_use // 2 + 1, len(created_courses)))
            remaining_votes = votes_to_use
            
            for course in voted_courses:
                if remaining_votes <= 0:
                    break
                vote_weight = min(random.randint(1, 3), remaining_votes)
                
                existing_vote = db.query(models.CourseVote).filter(
                    models.CourseVote.user_id == user.id,
                    models.CourseVote.course_id == course.id
                ).first()
                
                if not existing_vote:
                    vote = models.CourseVote(
                        user_id=user.id,
                        course_id=course.id,
                        vote_weight=vote_weight,
                        created_at=datetime.utcnow() - timedelta(days=random.randint(0, 30))
                    )
                    db.add(vote)
                    remaining_votes -= vote_weight
    
    training_requests_data = [
        {
            "user": created_users[1],
            "request_type": models.RequestTypeEnum.TOPIC,
            "title": "Advanced RAG Techniques",
            "description": "Need training on Retrieval Augmented Generation patterns and best practices",
            "business_justification": "Our team is building AI-powered search features and needs expertise in RAG",
            "status": models.RequestStatusEnum.PENDING
        },
        {
            "user": created_users[5],
            "request_type": models.RequestTypeEnum.COURSE,
            "title": "Agile AI Product Development",
            "description": "Request for a course covering AI integration in Agile workflows",
            "business_justification": "Will help streamline our product development cycle with AI tools",
            "status": models.RequestStatusEnum.UNDER_REVIEW
        },
        {
            "user": created_users[8],
            "request_type": models.RequestTypeEnum.USECASE,
            "title": "Customer Sentiment Analysis Implementation",
            "description": "How to implement sentiment analysis for customer feedback",
            "business_justification": "Need to analyze customer reviews and support tickets automatically",
            "status": models.RequestStatusEnum.PENDING
        }
    ]
    
    for request_data in training_requests_data:
        user = request_data.pop("user")
        status = request_data.pop("status")
        
        existing_request = db.query(models.TrainingRequest).filter(
            models.TrainingRequest.title == request_data["title"]
        ).first()
        
        if not existing_request:
            request = models.TrainingRequest(
                user_id=user.id,
                **request_data,
                status=status,
                created_at=datetime.utcnow() - timedelta(days=random.randint(5, 20))
            )
            db.add(request)
    
    sample_comments_data = [
        {
            "course_idx": 0,
            "user_idx": 1,
            "content": "Excellent course! The LangChain examples were very practical.",
            "comment_type": models.CommentTypeEnum.REVIEW
        },
        {
            "course_idx": 0,
            "user_idx": 2,
            "content": "Make sure you have Python 3.9+ installed before starting",
            "comment_type": models.CommentTypeEnum.PREREQUISITE
        },
        {
            "course_idx": 4,
            "user_idx": 5,
            "content": "This really helped me understand how to integrate AI into our sprint planning",
            "comment_type": models.CommentTypeEnum.IMPLEMENTATION
        },
        {
            "course_idx": 8,
            "user_idx": 8,
            "content": "Is there a follow-up course on advanced prompt engineering techniques?",
            "comment_type": models.CommentTypeEnum.QUESTION
        }
    ]
    
    for comment_data in sample_comments_data:
        course = created_courses[comment_data["course_idx"]]
        user = created_users[comment_data["user_idx"]]
        
        existing_comment = db.query(models.Comment).filter(
            models.Comment.content == comment_data["content"]
        ).first()
        
        if not existing_comment:
            comment = models.Comment(
                user_id=user.id,
                course_id=course.id,
                content=comment_data["content"],
                comment_type=comment_data["comment_type"],
                created_at=datetime.utcnow() - timedelta(days=random.randint(1, 30))
            )
            db.add(comment)
    
    db.commit()
    
    return {
        "message": "Database seeded successfully",
        "stats": {
            "users_created": len(created_users),
            "courses_created": len(created_courses),
            "training_requests": len(training_requests_data),
            "sample_comments": len(sample_comments_data)
        }
    }
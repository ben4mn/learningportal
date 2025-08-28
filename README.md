# 🤖 GenAI Training Hub

A modern web application for managing and discovering GenAI training resources with community engagement features. Built with FastAPI (Python), SQLite, and React.

## ✨ Features

- **🎯 Persona-Based Filtering**: Filter courses by role (Developer, PM, BA, etc.)
- **🗳️ Democratic Voting System**: Vote on courses with quarterly vote allocation
- **💬 Community Engagement**: Comment system with reviews, tips, and Q&A
- **📊 Progress Tracking**: Mark courses complete and track learning journey
- **💡 Training Requests**: Submit and vote on new training topic requests
- **🔧 Admin Dashboard**: Analytics, user management, and system controls
- **📱 Responsive Design**: Works on desktop, tablet, and mobile

## 🚀 Quick Start with Docker

### Prerequisites
- Docker and Docker Compose installed
- Port 8000 available

### Option 1: Docker Compose (Recommended)

```bash
# Clone and navigate to project
git clone <repository-url>
cd genai-training-hub

# Start the application
docker-compose up -d

# Initialize with demo data (optional)
curl -X POST http://localhost:8000/api/admin/seed-data \
  -H "Authorization: Bearer <admin-token>"

# Access the application
open http://localhost:8000
```

### Option 2: Manual Docker Build

```bash
# Build the image
docker build -t genai-training-hub .

# Run the container
docker run -d \
  -p 8000:8000 \
  -v $(pwd)/data:/app/data \
  -e DATABASE_URL=sqlite:///./data/genai_training_hub.db \
  -e SECRET_KEY=your-secret-key-here \
  genai-training-hub
```

## 🛠️ Development Setup

### Backend Development

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export DATABASE_URL=sqlite:///./genai_training_hub.db
export SECRET_KEY=dev-secret-key
export ADMIN_EMAIL=admin@company.com

# Run the server
uvicorn app.main:app --reload --port 8000

# Access API docs at http://localhost:8000/docs
```

### Frontend Development

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm start

# Access frontend at http://localhost:3000
```

## 📊 Demo Data

The application includes comprehensive demo data with:

- **30+ AI/ML Courses**: LinkedIn Learning courses mapped by role
- **20 Demo Users**: Across different personas and departments  
- **Sample Activity**: Completions, votes, comments, and requests
- **Admin User**: `admin@company.com` with full access

### Demo User Accounts

| Email | Role | Department |
|-------|------|------------|
| `admin@company.com` | Admin | - |
| `john.developer@company.com` | Developer | Engineering |
| `david.pm@company.com` | Project Manager | Product |
| `anna.ba@company.com` | Business Analyst | Business |
| `jennifer.hr@company.com` | HR Professional | Human Resources |

### Initialize Demo Data

```bash
# Via API (requires admin authentication)
curl -X POST http://localhost:8000/api/admin/seed-data \
  -H "Authorization: Bearer <token>"

# Or use the admin dashboard seed button
```

## 🎯 Key Use Cases

### For Individual Contributors
1. **Discover Relevant Training**: Filter by your role and expertise level
2. **Community Insights**: Read reviews and implementation tips from peers
3. **Vote for Priority**: Influence which courses get organizational focus
4. **Track Progress**: Mark completions and share usefulness ratings
5. **Request Training**: Submit requests for specific topics or use cases

### For Administrators  
1. **Monitor Engagement**: Track completion rates and user activity
2. **Identify Gaps**: See which roles need more training options
3. **Manage Content**: Add, update, and organize training resources
4. **Analyze ROI**: Export data and generate reports
5. **Foster Community**: Highlight valuable comments and discussions

## 🏗️ Architecture

### Tech Stack
- **Backend**: FastAPI (Python) with SQLAlchemy ORM
- **Database**: SQLite (easily migrated to PostgreSQL)
- **Frontend**: React with modern hooks and context
- **Authentication**: JWT-based with email login
- **Deployment**: Single Docker container

### Database Schema
- **Users**: Profiles, personas, voting quotas
- **Courses**: Content metadata, difficulty, platform
- **Votes**: Weighted voting with quarterly limits
- **Comments**: Threaded discussions with types
- **Requests**: Community-driven content requests
- **Completions**: Learning progress tracking

### API Structure
```
/api/auth/          # Authentication endpoints
/api/users/         # User management
/api/courses/       # Course CRUD and filtering
/api/votes/         # Voting system
/api/comments/      # Comment system  
/api/requests/      # Training requests
/api/admin/         # Administrative functions
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | Database connection string | `sqlite:///./genai_training_hub.db` |
| `SECRET_KEY` | JWT signing secret | `your-secret-key-here` |
| `ADMIN_EMAIL` | Initial admin user email | `admin@company.com` |
| `CORS_ORIGINS` | Allowed frontend origins | `http://localhost:3000` |
| `APP_ENV` | Environment (dev/prod) | `development` |

### Voting System Configuration
- **Quarterly Allocation**: 10 votes per user per quarter
- **Vote Weights**: 1-3 votes per course/request
- **Reset Schedule**: Manual via admin panel
- **Reallocation**: Users can remove votes to redistribute

## 📈 Analytics & Reporting

### Built-in Reports
- **Engagement Metrics**: Active users, completion rates, participation
- **Training Gap Analysis**: Course coverage by role, demand patterns  
- **Voting Analytics**: Department participation, trending content
- **Usage Statistics**: Platform adoption, feature utilization

### Export Options
- **User Data**: CSV export with completion history
- **Course Data**: CSV with voting and engagement metrics
- **Custom Reports**: Via API for integration with BI tools

## 🔒 Security Features

- **Input Validation**: Pydantic schemas for all API inputs
- **SQL Injection Prevention**: SQLAlchemy ORM with parameterized queries
- **XSS Protection**: Proper template escaping in React
- **Rate Limiting**: Voting and comment submission limits
- **JWT Authentication**: Secure token-based auth with expiration
- **CORS Configuration**: Restricted origins for API access

## 🚀 Production Deployment

### Recommended Production Setup
1. **Database**: Migrate to PostgreSQL for production scale
2. **Caching**: Add Redis for session management and course recommendations
3. **Container Orchestration**: Use Kubernetes for scaling and reliability
4. **Authentication**: Integrate with corporate SSO (SAML/OAuth)
5. **Monitoring**: Add logging, metrics, and health checks
6. **CDN**: Serve static assets via CDN for global performance

### Production Environment Variables
```bash
DATABASE_URL=postgresql://user:pass@host:5432/genai_hub
SECRET_KEY=your-production-secret-key
ADMIN_EMAIL=admin@yourcompany.com
CORS_ORIGINS=https://yourapp.com
APP_ENV=production
```

### Scaling Considerations
- **Database**: Index optimization for filtering and sorting
- **API**: Pagination for large datasets, background tasks
- **Frontend**: Code splitting, lazy loading, CDN deployment
- **Caching**: Course recommendations, trending calculations

## 🤝 Contributing

### Development Workflow
1. Fork and clone the repository
2. Set up development environment (see Development Setup)
3. Create feature branch: `git checkout -b feature/amazing-feature`
4. Make changes and test thoroughly
5. Commit with clear messages: `git commit -m 'Add amazing feature'`
6. Push to branch: `git push origin feature/amazing-feature`
7. Create Pull Request with detailed description

### Code Standards
- **Python**: Follow PEP 8, use type hints, document functions
- **JavaScript**: Use ESLint, prefer functional components and hooks
- **Testing**: Add unit tests for new features and API endpoints
- **Documentation**: Update README and API docs for changes

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

### Common Issues

**Database Connection Errors**
- Ensure SQLite file has write permissions
- Check DATABASE_URL environment variable
- Verify the data directory exists and is writable

**Frontend Build Issues**
- Clear npm cache: `npm cache clean --force`
- Delete node_modules and reinstall: `rm -rf node_modules && npm install`
- Check Node.js version compatibility (18+ recommended)

**Authentication Problems**
- Verify SECRET_KEY is set consistently
- Check JWT token expiration (24 hours default)
- Ensure CORS_ORIGINS includes your frontend URL

### Getting Help
- 📚 Check the [API Documentation](http://localhost:8000/docs) when running locally
- 🐛 Report bugs via GitHub Issues with reproduction steps
- 💡 Feature requests welcome via GitHub Discussions
- 📧 For deployment help, include environment details and logs

## 🎉 Success Metrics

### POC Goals
- ✅ Demonstrate persona-based filtering functionality
- ✅ Show voting system with quarterly constraints working
- ✅ Display meaningful analytics in admin dashboard
- ✅ Complete user flow from login to course completion
- ✅ Stable performance with 20-30 concurrent users
- ✅ Intuitive UI that non-technical users can navigate

### Production Readiness
- Migrate to production database (PostgreSQL)
- Implement comprehensive logging and monitoring
- Add automated testing and CI/CD pipeline  
- Scale for enterprise user base (1000+ users)
- Integrate with corporate systems (SSO, HRIS, LMS)
- Add mobile app or progressive web app features

---

Built with ❤️ for enhancing organizational AI learning and development.
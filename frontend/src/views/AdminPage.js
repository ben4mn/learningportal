import React, { useState, useEffect } from 'react';
import { 
  Settings, 
  BarChart3, 
  TrendingUp, 
  Target, 
  Users, 
  BookOpen, 
  Vote, 
  Lightbulb, 
  Trophy, 
  Star, 
  Database, 
  Sprout, 
  Download, 
  ClipboardList 
} from 'lucide-react';
import { adminService, voteService } from '../services/api';

function AdminPage() {
  const [stats, setStats] = useState(null);
  const [engagement, setEngagement] = useState(null);
  const [gaps, setGaps] = useState([]);
  const [leaderboard, setLeaderboard] = useState([]);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState('overview');

  useEffect(() => {
    fetchAdminData();
  }, []);

  const fetchAdminData = async () => {
    try {
      const [statsRes, engagementRes, gapsRes, leaderboardRes] = await Promise.all([
        adminService.getStats(),
        adminService.getEngagementReport(),
        adminService.getGapsAnalysis(),
        voteService.getLeaderboard()
      ]);
      
      setStats(statsRes.data);
      setEngagement(engagementRes.data);
      setGaps(gapsRes.data);
      setLeaderboard(leaderboardRes.data);
    } catch (error) {
      console.error('Failed to fetch admin data:', error);
    }
    setLoading(false);
  };

  const handleSeedData = async () => {
    if (!window.confirm('This will initialize the database with demo data. Continue?')) return;
    
    try {
      const response = await adminService.seedData();
      alert(`Database seeded successfully! ${JSON.stringify(response.data.stats)}`);
      fetchAdminData();
    } catch (error) {
      alert('Failed to seed database');
    }
  };

  const handleExport = async (type) => {
    try {
      const response = type === 'users' ? 
        await adminService.exportUsers() : 
        await adminService.exportCourses();
      
      const blob = new Blob([response.data], { type: 'text/csv' });
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.style.display = 'none';
      a.href = url;
      a.download = `${type}.csv`;
      document.body.appendChild(a);
      a.click();
      window.URL.revokeObjectURL(url);
    } catch (error) {
      alert(`Failed to export ${type}`);
    }
  };

  if (loading) {
    return <div className="loading">Loading admin dashboard...</div>;
  }

  return (
    <div className="admin-page">
      <div className="admin-container">
        <h1 className="flex items-center gap-2">
          <Settings className="w-6 h-6" />
          Admin Dashboard
        </h1>
        
        <div className="admin-tabs">
          <button 
            className={activeTab === 'overview' ? 'active' : ''}
            onClick={() => setActiveTab('overview')}
          >
            <BarChart3 className="w-4 h-4 inline mr-2" />Overview
          </button>
          <button 
            className={activeTab === 'engagement' ? 'active' : ''}
            onClick={() => setActiveTab('engagement')}
          >
            <TrendingUp className="w-4 h-4 inline mr-2" />Engagement
          </button>
          <button 
            className={activeTab === 'gaps' ? 'active' : ''}
            onClick={() => setActiveTab('gaps')}
          >
            <Target className="w-4 h-4 inline mr-2" />Training Gaps
          </button>
          <button 
            className={activeTab === 'actions' ? 'active' : ''}
            onClick={() => setActiveTab('actions')}
          >
            ⚡ Actions
          </button>
        </div>

        {activeTab === 'overview' && stats && (
          <div className="overview-tab">
            <div className="stats-grid">
              <div className="stat-card">
                <h3 className="flex items-center gap-2">
                  <Users className="w-5 h-5" />Total Users
                </h3>
                <div className="stat-number">{stats.total_users}</div>
                <small>{stats.active_users} active</small>
              </div>
              
              <div className="stat-card">
                <h3 className="flex items-center gap-2">
                  <BookOpen className="w-5 h-5" />Total Courses
                </h3>
                <div className="stat-number">{stats.total_courses}</div>
              </div>
              
              <div className="stat-card">
                <h3>✅ Completions</h3>
                <div className="stat-number">{stats.total_completions}</div>
              </div>
              
              <div className="stat-card">
                <h3 className="flex items-center gap-2">
                  <Vote className="w-5 h-5" />Votes Cast
                </h3>
                <div className="stat-number">{stats.total_votes_cast}</div>
              </div>
              
              <div className="stat-card">
                <h3 className="flex items-center gap-2">
                  <Lightbulb className="w-5 h-5" />Pending Requests
                </h3>
                <div className="stat-number">{stats.pending_requests}</div>
              </div>
            </div>

            <div className="leaderboard-section">
              <h2 className="flex items-center gap-2">
                <Trophy className="w-5 h-5" />Department Voting Leaderboard
              </h2>
              <div className="leaderboard-table">
                <table>
                  <thead>
                    <tr>
                      <th>Department</th>
                      <th>Users</th>
                      <th>Votes Cast</th>
                      <th>Participation Rate</th>
                    </tr>
                  </thead>
                  <tbody>
                    {leaderboard.map((dept, index) => (
                      <tr key={dept.department}>
                        <td>
                          {dept.department}
                        </td>
                        <td>{dept.user_count}</td>
                        <td>{dept.votes_cast}</td>
                        <td>{dept.participation_rate.toFixed(1)}%</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'engagement' && engagement && (
          <div className="engagement-tab">
            <h2 className="flex items-center gap-2">
              <TrendingUp className="w-5 h-5" />30-Day Engagement Report
            </h2>
            <div className="engagement-stats">
              <div className="stat-card">
                <h3>Active Users</h3>
                <div className="stat-number">{engagement.active_users_30d}</div>
              </div>
              
              <div className="stat-card">
                <h3>Course Completions</h3>
                <div className="stat-number">{engagement.completions_30d}</div>
              </div>
              
              <div className="stat-card">
                <h3>Votes Cast</h3>
                <div className="stat-number">{engagement.votes_cast_30d}</div>
              </div>
              
              <div className="stat-card">
                <h3>Comments Added</h3>
                <div className="stat-number">{engagement.comments_30d}</div>
              </div>
              
              <div className="stat-card">
                <h3>New Requests</h3>
                <div className="stat-number">{engagement.new_requests_30d}</div>
              </div>
            </div>
            
            {engagement.most_active_persona && (
              <div className="most-active">
                <h3 className="flex items-center gap-2">
                  <Star className="w-5 h-5" />Most Active Role
                </h3>
                <p>{engagement.most_active_persona[0]} ({engagement.most_active_persona[1]} active users)</p>
              </div>
            )}
          </div>
        )}

        {activeTab === 'gaps' && (
          <div className="gaps-tab">
            <h2 className="flex items-center gap-2">
              <Target className="w-5 h-5" />Training Gaps Analysis
            </h2>
            <div className="gaps-table">
              <table>
                <thead>
                  <tr>
                    <th>Persona</th>
                    <th>Users</th>
                    <th>Available Courses</th>
                    <th>Avg Completions</th>
                    <th>Pending Requests</th>
                    <th>Engagement Score</th>
                  </tr>
                </thead>
                <tbody>
                  {gaps.map(gap => (
                    <tr key={gap.persona}>
                      <td>{gap.persona}</td>
                      <td>{gap.user_count}</td>
                      <td>{gap.available_courses}</td>
                      <td>{gap.avg_completions_per_user}</td>
                      <td>{gap.pending_requests}</td>
                      <td>
                        <span className={`engagement-badge ${
                          gap.engagement_score >= 50 ? 'high' : 
                          gap.engagement_score >= 25 ? 'medium' : 'low'
                        }`}>
                          {gap.engagement_score}%
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {activeTab === 'actions' && (
          <div className="actions-tab">
            <h2>⚡ Administrative Actions</h2>
            
            <div className="action-section">
              <h3 className="flex items-center gap-2">
                <Database className="w-5 h-5" />Data Management
              </h3>
              <div className="action-buttons">
                <button onClick={handleSeedData} className="action-btn seed-btn">
                  <Sprout className="w-4 h-4 inline mr-2" />Seed Demo Data
                </button>
                <button onClick={() => handleExport('users')} className="action-btn export-btn">
                  <Download className="w-4 h-4 inline mr-2" />Export Users CSV
                </button>
                <button onClick={() => handleExport('courses')} className="action-btn export-btn">
                  <Download className="w-4 h-4 inline mr-2" />Export Courses CSV
                </button>
              </div>
            </div>

            <div className="action-section">
              <h3 className="flex items-center gap-2">
                <ClipboardList className="w-5 h-5" />Quick Actions
              </h3>
              <div className="quick-actions">
                <div className="action-item">
                  <strong>Reset Quarterly Votes:</strong>
                  <p>Reset all users' votes for the new quarter (manually via API)</p>
                </div>
                <div className="action-item">
                  <strong>Bulk Course Updates:</strong>
                  <p>Use the API endpoints to update multiple courses at once</p>
                </div>
                <div className="action-item">
                  <strong>User Management:</strong>
                  <p>Create, update, or deactivate users through the API</p>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default AdminPage;
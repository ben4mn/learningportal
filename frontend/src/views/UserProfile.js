import React, { useState, useEffect } from 'react';
import { User, BookOpen, Vote, ThumbsUp, ThumbsDown, Lightbulb, Trash2, HelpCircle } from 'lucide-react';
import { userService, voteService } from '../services/api';

function UserProfile({ user }) {
  const [completions, setCompletions] = useState([]);
  const [votes, setVotes] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchUserData();
  }, []);

  const fetchUserData = async () => {
    try {
      const [completionsRes, votesRes] = await Promise.all([
        userService.getUserCompletions(user.id),
        voteService.getMyVotes()
      ]);
      
      setCompletions(completionsRes.data);
      setVotes(votesRes.data);
    } catch (error) {
      console.error('Failed to fetch user data:', error);
    }
    setLoading(false);
  };

  const handleRemoveVote = async (voteId) => {
    if (!window.confirm('Are you sure you want to remove this vote?')) return;
    
    try {
      await voteService.removeVote(voteId);
      alert('Vote removed successfully!');
      fetchUserData();
      // Refresh page to update vote count in navbar
      window.location.reload();
    } catch (error) {
      alert('Failed to remove vote');
    }
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'long',
      day: 'numeric'
    });
  };

  const getUsefulnessIcon = (useful) => {
    if (useful === null) return <HelpCircle className="w-4 h-4 text-gray-500" />;
    return useful ? <ThumbsUp className="w-4 h-4 text-green-600" /> : <ThumbsDown className="w-4 h-4 text-red-600" />;
  };

  const getTimeToApplyColor = (timeToApply) => {
    switch (timeToApply) {
      case 'Immediately': return '#28a745';
      case 'Within Week': return '#ffc107';
      case 'Within Month': return '#fd7e14';
      case 'Not Yet': return '#6c757d';
      default: return '#dee2e6';
    }
  };

  if (loading) {
    return <div className="loading">Loading profile...</div>;
  }

  const completionRate = completions.length > 0 ? 
    Math.round((completions.filter(c => c.found_useful).length / completions.length) * 100) : 0;

  return (
    <div className="profile-page">
      <div className="profile-container">
        <div className="profile-header">
          <h1 className="flex items-center gap-2">
            <User className="w-6 h-6" />User Profile
          </h1>
          <div className="user-info">
            <div className="info-card">
              <h3>{user.full_name}</h3>
              <p>{user.email}</p>
              {user.persona && <p className="persona">Role: {user.persona}</p>}
              {user.department && <p className="department">Department: {user.department}</p>}
            </div>
          </div>
        </div>

        <div className="profile-stats">
          <div className="stat-card">
            <h3>Voting Status</h3>
            <div className="stat-number">{user.votes_remaining}/10</div>
            <p>Votes Remaining</p>
          </div>
          
          <div className="stat-card">
            <h3>Courses Completed</h3>
            <div className="stat-number">{completions.length}</div>
            <p>Total Completions</p>
          </div>
          
          <div className="stat-card">
            <h3>Satisfaction Rate</h3>
            <div className="stat-number">{completionRate}%</div>
            <p>Found Useful</p>
          </div>
          
          <div className="stat-card">
            <h3>Active Votes</h3>
            <div className="stat-number">{votes.length}</div>
            <p>Courses Voted</p>
          </div>
        </div>

        <div className="profile-sections">
          <div className="section">
            <h2 className="flex items-center gap-2">
              <BookOpen className="w-5 h-5" />Completed Courses ({completions.length})
            </h2>
            {completions.length === 0 ? (
              <p className="empty-state">No completed courses yet. Start learning!</p>
            ) : (
              <div className="completions-list">
                {completions.map(completion => (
                  <div key={completion.course_id} className="completion-card">
                    <div className="completion-header">
                      <h4>{completion.course?.title || 'Course Title'}</h4>
                      <div className="completion-meta">
                        <span className="completion-date">
                          ✅ {formatDate(completion.completed_at)}
                        </span>
                        <span className="usefulness">
                          {getUsefulnessIcon(completion.found_useful)} 
                          {completion.found_useful === null ? 'Not rated' : 
                           completion.found_useful ? 'Found useful' : 'Not useful'}
                        </span>
                      </div>
                    </div>
                    
                    {completion.time_to_apply && (
                      <div className="time-to-apply">
                        <span 
                          className="time-badge"
                          style={{ backgroundColor: getTimeToApplyColor(completion.time_to_apply) }}
                        >
                          ⏰ Apply: {completion.time_to_apply}
                        </span>
                      </div>
                    )}
                  </div>
                ))}
              </div>
            )}
          </div>

          <div className="section">
            <h2 className="flex items-center gap-2">
              <Vote className="w-5 h-5" />Active Votes ({votes.length})
            </h2>
            {votes.length === 0 ? (
              <p className="empty-state">No active votes. Browse courses to start voting!</p>
            ) : (
              <div className="votes-list">
                {votes.map(vote => (
                  <div key={vote.id} className="vote-card">
                    <div className="vote-content">
                      <h4>{vote.course?.title || vote.training_request?.title || 'Item'}</h4>
                      <div className="vote-meta">
                        <span className="vote-weight">
                          Weight: {vote.vote_weight} vote{vote.vote_weight > 1 ? 's' : ''}
                        </span>
                        <span className="vote-date">
                          Cast: {formatDate(vote.created_at)}
                        </span>
                        <span className="vote-type">
                          {vote.course_id ? 
                            <><BookOpen className="w-4 h-4" /> Course</> : 
                            <><Lightbulb className="w-4 h-4" /> Request</>
                          }
                        </span>
                      </div>
                    </div>
                    
                    <button 
                      onClick={() => handleRemoveVote(vote.id)}
                      className="remove-vote-btn"
                      title="Remove this vote and get your votes back"
                    >
                      <Trash2 className="w-4 h-4 inline mr-1" />Remove
                    </button>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>

        <div className="profile-tips">
          <h3 className="flex items-center gap-2">
            <Lightbulb className="w-5 h-5" />Profile Tips
          </h3>
          <ul>
            <li>Complete courses and rate them to help others make informed decisions</li>
            <li>Use all your votes each quarter to influence which content gets prioritized</li>
            <li>You can remove votes to reallocate them to other courses</li>
            <li>Check back regularly for new courses relevant to your role</li>
          </ul>
        </div>
      </div>
    </div>
  );
}

export default UserProfile;
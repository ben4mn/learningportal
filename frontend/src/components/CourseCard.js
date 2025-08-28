import React, { useState } from 'react';
import { ExternalLink, GraduationCap, Building2, BookOpen, Clock, TrendingUp, ThumbsUp, CheckCircle, Star, MessageSquare } from 'lucide-react';
import VoteWidget from './VoteWidget';
import CommentSection from './CommentSection';

function CourseCard({ course, user, onVote, onComplete, showTrending = false }) {
  const [showComments, setShowComments] = useState(false);
  const [showCompleteModal, setShowCompleteModal] = useState(false);
  const [completionData, setCompletionData] = useState({
    found_useful: null,
    time_to_apply: ''
  });

  const handleComplete = () => {
    onComplete(course.id, completionData);
    setShowCompleteModal(false);
  };

  const getDifficultyColor = (difficulty) => {
    switch (difficulty) {
      case 'Beginner': return '#28a745';
      case 'Intermediate': return '#ffc107';
      case 'Advanced': return '#dc3545';
      default: return '#6c757d';
    }
  };

  const getPlatformIcon = (platform) => {
    switch (platform) {
      case 'LinkedIn Learning': return <ExternalLink className="w-4 h-4" />;
      case 'Coursera': return <GraduationCap className="w-4 h-4" />;
      case 'Internal': return <Building2 className="w-4 h-4" />;
      default: return <BookOpen className="w-4 h-4" />;
    }
  };

  return (
    <div className={`course-card ${showTrending ? 'trending' : ''}`}>
      {showTrending && (
        <div className="trending-badge">
          <TrendingUp className="w-3 h-3 inline mr-1" />Trending
        </div>
      )}
      
      <div className="course-header">
        <h3 className="course-title">{course.title}</h3>
        <div className="course-meta">
          <span className="platform flex items-center gap-1">
            {getPlatformIcon(course.platform)}
            {course.platform}
          </span>
          <span 
            className="difficulty"
            style={{ backgroundColor: getDifficultyColor(course.difficulty) }}
          >
            {course.difficulty}
          </span>
          {course.duration_hours && (
            <span className="duration flex items-center gap-1">
              <Clock className="w-4 h-4" />
              {course.duration_hours}h
            </span>
          )}
        </div>
      </div>

      <div className="course-description">
        <p>{course.description}</p>
      </div>

      <div className="course-stats">
        <div className="stats-row">
          <span className="stat flex items-center gap-1">
            <ThumbsUp className="w-4 h-4" />
            {course.total_votes || 0} votes
          </span>
          <span className="stat flex items-center gap-1">
            <CheckCircle className="w-4 h-4" />
            {course.total_completions || 0} completed
          </span>
          {course.usefulness_rating && (
            <span className="stat flex items-center gap-1">
              <Star className="w-4 h-4" />
              {course.usefulness_rating.toFixed(1)}% useful
            </span>
          )}
        </div>
      </div>

      <div className="course-actions">
        <VoteWidget 
          courseId={course.id}
          userVotesRemaining={user.votes_remaining}
          onVote={onVote}
        />
        
        <a 
          href={course.url} 
          target="_blank" 
          rel="noopener noreferrer"
          className="course-link-btn"
        >
          View Course
        </a>
        
        <button 
          onClick={() => setShowCompleteModal(true)}
          className="complete-btn"
        >
          Mark Complete
        </button>
        
        <button 
          onClick={() => setShowComments(!showComments)}
          className="comments-btn flex items-center gap-1"
        >
          <MessageSquare className="w-4 h-4" />
          Comments
        </button>
      </div>

      {showComments && (
        <CommentSection courseId={course.id} user={user} />
      )}

      {showCompleteModal && (
        <div className="modal-overlay" onClick={() => setShowCompleteModal(false)}>
          <div className="modal" onClick={(e) => e.stopPropagation()}>
            <h3>Mark Course as Completed</h3>
            
            <div className="completion-form">
              <div className="form-group">
                <label>Did you find this course useful?</label>
                <div className="radio-group">
                  <label>
                    <input 
                      type="radio" 
                      name="useful" 
                      value="true"
                      onChange={() => setCompletionData({...completionData, found_useful: true})}
                    />
                    Yes
                  </label>
                  <label>
                    <input 
                      type="radio" 
                      name="useful" 
                      value="false"
                      onChange={() => setCompletionData({...completionData, found_useful: false})}
                    />
                    No
                  </label>
                </div>
              </div>

              <div className="form-group">
                <label>When do you plan to apply what you learned?</label>
                <select 
                  value={completionData.time_to_apply}
                  onChange={(e) => setCompletionData({...completionData, time_to_apply: e.target.value})}
                >
                  <option value="">Select...</option>
                  <option value="Immediately">Immediately</option>
                  <option value="Within Week">Within a Week</option>
                  <option value="Within Month">Within a Month</option>
                  <option value="Not Yet">Not Yet</option>
                </select>
              </div>

              <div className="modal-actions">
                <button onClick={handleComplete} className="confirm-btn">
                  Mark as Completed
                </button>
                <button onClick={() => setShowCompleteModal(false)} className="cancel-btn">
                  Cancel
                </button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default CourseCard;
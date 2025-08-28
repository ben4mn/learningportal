import React, { useState, useEffect } from 'react';
import { courseService, commentService } from '../services/api';

const COMMENT_TYPES = [
  { value: 'Review', label: '📝 Review', color: '#007bff' },
  { value: 'Implementation', label: '⚡ Implementation', color: '#28a745' },
  { value: 'Prerequisite', label: '⚠️ Prerequisite', color: '#ffc107' },
  { value: 'Question', label: '❓ Question', color: '#6f42c1' }
];

function CommentSection({ courseId, user }) {
  const [comments, setComments] = useState([]);
  const [loading, setLoading] = useState(true);
  const [newComment, setNewComment] = useState({
    content: '',
    comment_type: 'Review'
  });
  const [isSubmitting, setIsSubmitting] = useState(false);

  useEffect(() => {
    fetchComments();
  }, [courseId]);

  const fetchComments = async () => {
    try {
      const response = await courseService.getComments(courseId);
      setComments(response.data);
    } catch (error) {
      console.error('Failed to fetch comments:', error);
    }
    setLoading(false);
  };

  const handleSubmitComment = async (e) => {
    e.preventDefault();
    if (!newComment.content.trim()) return;

    setIsSubmitting(true);
    try {
      await commentService.addComment({
        ...newComment,
        course_id: courseId
      });
      setNewComment({ content: '', comment_type: 'Review' });
      await fetchComments();
    } catch (error) {
      console.error('Failed to add comment:', error);
      alert('Failed to add comment');
    }
    setIsSubmitting(false);
  };

  const getCommentTypeStyle = (type) => {
    const typeConfig = COMMENT_TYPES.find(t => t.value === type);
    return {
      color: typeConfig?.color || '#000',
      fontWeight: 'bold'
    };
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  if (loading) {
    return <div className="comments-loading">Loading comments...</div>;
  }

  return (
    <div className="comment-section">
      <h4>Comments ({comments.length})</h4>
      
      <form onSubmit={handleSubmitComment} className="comment-form">
        <div className="form-row">
          <select 
            value={newComment.comment_type}
            onChange={(e) => setNewComment({...newComment, comment_type: e.target.value})}
            className="comment-type-select"
          >
            {COMMENT_TYPES.map(type => (
              <option key={type.value} value={type.value}>
                {type.label}
              </option>
            ))}
          </select>
          
          <button type="submit" disabled={isSubmitting} className="submit-comment-btn">
            {isSubmitting ? 'Posting...' : 'Post'}
          </button>
        </div>
        
        <textarea
          value={newComment.content}
          onChange={(e) => setNewComment({...newComment, content: e.target.value})}
          placeholder="Share your thoughts, tips, or questions about this course..."
          rows={3}
          className="comment-textarea"
          disabled={isSubmitting}
        />
      </form>

      <div className="comments-list">
        {comments.length === 0 ? (
          <p className="no-comments">No comments yet. Be the first to share your thoughts!</p>
        ) : (
          comments.map(comment => (
            <div key={comment.id} className={`comment ${comment.is_highlighted ? 'highlighted' : ''}`}>
              <div className="comment-header">
                <span className="comment-author">{comment.user?.full_name || 'Anonymous'}</span>
                <span 
                  className="comment-type"
                  style={getCommentTypeStyle(comment.comment_type)}
                >
                  {COMMENT_TYPES.find(t => t.value === comment.comment_type)?.label || comment.comment_type}
                </span>
                <span className="comment-date">{formatDate(comment.created_at)}</span>
                {comment.is_highlighted && (
                  <span className="highlighted-badge">⭐ Highlighted</span>
                )}
              </div>
              <div className="comment-content">
                {comment.content}
              </div>
              {comment.edited_at && (
                <div className="comment-edited">
                  Edited {formatDate(comment.edited_at)}
                </div>
              )}
            </div>
          ))
        )}
      </div>
    </div>
  );
}

export default CommentSection;
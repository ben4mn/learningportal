import React, { useState, useEffect } from 'react';
import { TrendingUp, Target, BookOpen } from 'lucide-react';
import CourseCard from '../components/CourseCard';
import PersonaSelector from '../components/PersonaSelector';
import RequestForm from '../components/RequestForm';
import { courseService, requestService, voteService } from '../services/api';

function HomePage({ user }) {
  const [courses, setCourses] = useState([]);
  const [trending, setTrending] = useState([]);
  const [topRequests, setTopRequests] = useState([]);
  const [selectedPersona, setSelectedPersona] = useState(user.persona || '');
  const [loading, setLoading] = useState(true);
  const [showRequestForm, setShowRequestForm] = useState(false);

  useEffect(() => {
    fetchData();
  }, [selectedPersona]);

  const fetchData = async () => {
    setLoading(true);
    try {
      const [coursesRes, trendingRes, requestsRes] = await Promise.all([
        courseService.getCourses({ persona: selectedPersona, limit: 20 }),
        courseService.getTrending(),
        requestService.getTopRequests()
      ]);
      
      setCourses(coursesRes.data);
      setTrending(trendingRes.data);
      setTopRequests(requestsRes.data);
    } catch (error) {
      console.error('Failed to fetch data:', error);
    }
    setLoading(false);
  };

  const handlePersonaChange = (persona) => {
    setSelectedPersona(persona);
    localStorage.setItem('selectedPersona', persona);
  };

  const handleVote = async (courseId, weight) => {
    try {
      await voteService.castVote({ course_id: courseId, vote_weight: weight });
      // Refresh data to show updated vote counts
      fetchData();
      // Update user's remaining votes in parent component
      window.location.reload();
    } catch (error) {
      alert('Failed to cast vote. You may not have enough votes remaining.');
    }
  };

  const handleCourseComplete = async (courseId, completionData) => {
    try {
      await courseService.completeCourse(courseId, completionData);
      alert('Course marked as completed!');
      fetchData();
    } catch (error) {
      alert('Failed to mark course as completed.');
    }
  };

  if (loading) {
    return <div className="loading">Loading courses...</div>;
  }

  return (
    <div className="home-page">
      <div className="main-content">
        <div className="content-header">
          <PersonaSelector 
            selected={selectedPersona} 
            onChange={handlePersonaChange} 
          />
          <button 
            onClick={() => setShowRequestForm(!showRequestForm)}
            className="request-btn"
          >
            {showRequestForm ? 'Hide Request Form' : 'Request New Training'}
          </button>
        </div>

        {showRequestForm && (
          <RequestForm 
            user={user}
            onClose={() => setShowRequestForm(false)}
            onSubmit={() => {
              setShowRequestForm(false);
              fetchData();
            }}
          />
        )}

        <div className="dashboard-grid">
          <div className="trending-section">
            <h2 className="flex items-center gap-2"><TrendingUp className="w-5 h-5" />Trending This Week</h2>
            <div className="course-grid">
              {trending.map(course => (
                <CourseCard 
                  key={course.id} 
                  course={course} 
                  user={user}
                  onVote={handleVote}
                  onComplete={handleCourseComplete}
                  showTrending
                />
              ))}
            </div>
          </div>

          <div className="requests-section">
            <h2 className="flex items-center gap-2"><Target className="w-5 h-5" />Top Training Requests</h2>
            <div className="requests-list">
              {topRequests.map(request => (
                <div key={request.id} className="request-card">
                  <h3>{request.title}</h3>
                  <p>{request.description}</p>
                  <div className="request-meta">
                    <span className="request-type">{request.request_type}</span>
                    <span className="vote-count">{request.total_votes} votes</span>
                  </div>
                </div>
              ))}
            </div>
          </div>

          <div className="courses-section">
            <h2 className="flex items-center gap-2">
              <BookOpen className="w-5 h-5" />
              {selectedPersona ? `Courses for ${selectedPersona}` : 'All Courses'}
            </h2>
            <div className="course-grid">
              {courses.map(course => (
                <CourseCard 
                  key={course.id} 
                  course={course} 
                  user={user}
                  onVote={handleVote}
                  onComplete={handleCourseComplete}
                />
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default HomePage;
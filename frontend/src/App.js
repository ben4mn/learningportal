import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import HomePage from './views/HomePage';
import AdminPage from './views/AdminPage';
import UserProfile from './views/UserProfile';
import LoginPage from './views/LoginPage';
import { api, setAuthToken } from './services/api';
import './App.css';
import './App-fixes.css';

function App() {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const token = localStorage.getItem('token');
    if (token) {
      setAuthToken(token);
      fetchCurrentUser();
    } else {
      setLoading(false);
    }
  }, []);

  const fetchCurrentUser = async () => {
    try {
      const response = await api.get('/auth/me');
      setUser(response.data);
    } catch (error) {
      localStorage.removeItem('token');
      setAuthToken(null);
    }
    setLoading(false);
  };

  const handleLogin = async (email) => {
    try {
      const response = await api.post('/auth/login', { email });
      const { access_token } = response.data;
      localStorage.setItem('token', access_token);
      setAuthToken(access_token);
      await fetchCurrentUser();
      return true;
    } catch (error) {
      console.error('Login failed:', error);
      return false;
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('token');
    setAuthToken(null);
    setUser(null);
  };

  if (loading) {
    return <div className="loading">Loading...</div>;
  }

  return (
    <Router>
      <div className="App">
        <nav className="navbar">
          <div className="nav-container">
            <h1 className="nav-title">GenAI Training Hub</h1>
            {user && (
              <div className="nav-user">
                <span>Welcome, {user.full_name}</span>
                <span className="votes-badge">Votes: {user.votes_remaining}/10</span>
                {user.is_admin && (
                  <a href="/admin" className="admin-link">Admin Panel</a>
                )}
                <a href="/profile" className="profile-link">Profile</a>
                <button onClick={handleLogout} className="logout-btn">Logout</button>
              </div>
            )}
          </div>
        </nav>

        <Routes>
          <Route 
            path="/login" 
            element={
              user ? <Navigate to="/" /> : <LoginPage onLogin={handleLogin} />
            } 
          />
          <Route 
            path="/" 
            element={
              user ? <HomePage user={user} /> : <Navigate to="/login" />
            } 
          />
          <Route 
            path="/admin" 
            element={
              user && user.is_admin ? <AdminPage /> : <Navigate to="/" />
            } 
          />
          <Route 
            path="/profile" 
            element={
              user ? <UserProfile user={user} /> : <Navigate to="/login" />
            } 
          />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
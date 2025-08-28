import React, { useState } from 'react';
import { 
  Brain, 
  Shield, 
  Code, 
  ClipboardList, 
  BarChart3, 
  Users, 
  Target, 
  ThumbsUp, 
  MessageSquare, 
  GraduationCap, 
  Lightbulb 
} from 'lucide-react';

function LoginPage({ onLogin }) {
  const [email, setEmail] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!email.trim()) {
      setError('Please enter your email address');
      return;
    }

    if (!email.includes('@')) {
      setError('Please enter a valid email address');
      return;
    }

    setIsLoading(true);
    setError('');

    try {
      const success = await onLogin(email);
      if (!success) {
        setError('Login failed. Please try again.');
      }
    } catch (error) {
      setError('Login failed. Please check your email and try again.');
    }
    
    setIsLoading(false);
  };

  const handleDemoLogin = (demoEmail) => {
    setEmail(demoEmail);
  };

  return (
    <div className="login-page">
      <div className="login-container">
        <div className="login-header">
          <h1><Brain className="inline w-8 h-8 mr-2" />GenAI Training Hub</h1>
          <p>Discover and vote on AI training resources for your role</p>
        </div>

        <form onSubmit={handleSubmit} className="login-form">
          <div className="form-group">
            <label htmlFor="email">Company Email Address</label>
            <input
              id="email"
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="your.email@company.com"
              required
              disabled={isLoading}
            />
          </div>

          {error && (
            <div className="error-message">{error}</div>
          )}

          <button type="submit" disabled={isLoading} className="login-btn">
            {isLoading ? 'Signing in...' : 'Sign In'}
          </button>
        </form>

        <div className="login-info">
          <h3 className="flex items-center gap-2"><Shield className="w-5 h-5" />For Demo Purposes</h3>
          <p>Click any button below to login as a demo user:</p>
          
          <div className="demo-users">
            <button 
              onClick={() => handleDemoLogin('admin@gbt.com')}
              className="demo-btn admin"
            >
              <Shield className="w-4 h-4 inline mr-1" />Admin User
            </button>
            <button 
              onClick={() => handleDemoLogin('john.developer@company.com')}
              className="demo-btn developer"
            >
              <Code className="w-4 h-4 inline mr-1" />Developer
            </button>
            <button 
              onClick={() => handleDemoLogin('david.pm@company.com')}
              className="demo-btn pm"
            >
              <ClipboardList className="w-4 h-4 inline mr-1" />Project Manager
            </button>
            <button 
              onClick={() => handleDemoLogin('anna.ba@company.com')}
              className="demo-btn ba"
            >
              <BarChart3 className="w-4 h-4 inline mr-1" />Business Analyst
            </button>
            <button 
              onClick={() => handleDemoLogin('jennifer.hr@company.com')}
              className="demo-btn hr"
            >
              <Users className="w-4 h-4 inline mr-1" />HR Professional
            </button>
          </div>
        </div>

        <div className="login-features">
          <h3>Platform Features</h3>
          <ul>
            <li className="flex items-center gap-2"><Target className="w-4 h-4" />Filter courses by your role and expertise level</li>
            <li className="flex items-center gap-2"><ThumbsUp className="w-4 h-4" />Vote for courses you want to see prioritized</li>
            <li className="flex items-center gap-2"><MessageSquare className="w-4 h-4" />Share reviews and implementation tips</li>
            <li className="flex items-center gap-2"><GraduationCap className="w-4 h-4" />Track your learning progress and completions</li>
            <li className="flex items-center gap-2"><Lightbulb className="w-4 h-4" />Request new training topics and use cases</li>
          </ul>
        </div>
      </div>
    </div>
  );
}

export default LoginPage;
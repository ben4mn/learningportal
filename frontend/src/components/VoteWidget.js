import React, { useState } from 'react';

function VoteWidget({ courseId, userVotesRemaining, onVote }) {
  const [selectedWeight, setSelectedWeight] = useState(1);
  const [isVoting, setIsVoting] = useState(false);

  const handleVote = async () => {
    if (userVotesRemaining < selectedWeight) {
      alert(`You only have ${userVotesRemaining} votes remaining`);
      return;
    }

    setIsVoting(true);
    try {
      await onVote(courseId, selectedWeight);
    } catch (error) {
      console.error('Vote failed:', error);
    }
    setIsVoting(false);
  };

  if (userVotesRemaining === 0) {
    return (
      <div className="vote-widget disabled">
        <span className="no-votes">No votes remaining</span>
      </div>
    );
  }

  return (
    <div className="vote-widget">
      <div className="vote-weight-selector">
        <label htmlFor={`weight-${courseId}`}>Vote Weight:</label>
        <select 
          id={`weight-${courseId}`}
          value={selectedWeight} 
          onChange={(e) => setSelectedWeight(parseInt(e.target.value))}
          disabled={isVoting}
        >
          {[1, 2, 3].map(weight => (
            <option 
              key={weight} 
              value={weight}
              disabled={weight > userVotesRemaining}
            >
              {weight} vote{weight > 1 ? 's' : ''}
            </option>
          ))}
        </select>
      </div>
      
      <button 
        onClick={handleVote}
        disabled={isVoting || userVotesRemaining < selectedWeight}
        className="vote-btn"
      >
        {isVoting ? 'Voting...' : `Cast ${selectedWeight} Vote${selectedWeight > 1 ? 's' : ''}`}
      </button>
      
      <div className="votes-remaining">
        {userVotesRemaining} votes left
      </div>
    </div>
  );
}

export default VoteWidget;
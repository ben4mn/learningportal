import React, { useState } from 'react';
import { requestService } from '../services/api';

const REQUEST_TYPES = [
  { 
    value: 'Topic', 
    label: 'Topic Request',
    description: 'Request training on a specific AI/ML topic or technology',
    placeholder: 'e.g., Advanced RAG techniques, Vector databases, Fine-tuning LLMs'
  },
  { 
    value: 'Course', 
    label: 'Course Request',
    description: 'Request a specific course or learning path',
    placeholder: 'e.g., "Advanced Prompt Engineering Course", "AI Ethics Certification"'
  },
  { 
    value: 'UseCase', 
    label: 'Use Case Request',
    description: 'Request training for a specific business use case',
    placeholder: 'e.g., Customer service chatbots, Document analysis automation'
  }
];

function RequestForm({ user, onClose, onSubmit }) {
  const [formData, setFormData] = useState({
    request_type: 'Topic',
    title: '',
    description: '',
    business_justification: ''
  });
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [charCount, setCharCount] = useState(0);

  const selectedType = REQUEST_TYPES.find(t => t.value === formData.request_type);

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!formData.title.trim() || !formData.description.trim() || !formData.business_justification.trim()) {
      alert('Please fill in all fields');
      return;
    }

    setIsSubmitting(true);
    try {
      await requestService.submitRequest(formData);
      alert('Training request submitted successfully!');
      onSubmit();
    } catch (error) {
      console.error('Failed to submit request:', error);
      alert('Failed to submit request. Please try again.');
    }
    setIsSubmitting(false);
  };

  const handleDescriptionChange = (e) => {
    const text = e.target.value;
    setCharCount(text.length);
    setFormData({...formData, description: text});
  };

  return (
    <div className="request-form-container">
      <div className="request-form">
        <div className="form-header">
          <h3>🎯 Request New Training</h3>
          <button onClick={onClose} className="close-btn">×</button>
        </div>

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Request Type</label>
            <div className="request-type-options">
              {REQUEST_TYPES.map(type => (
                <label key={type.value} className="radio-option">
                  <input
                    type="radio"
                    name="request_type"
                    value={type.value}
                    checked={formData.request_type === type.value}
                    onChange={(e) => setFormData({...formData, request_type: e.target.value})}
                  />
                  <div className="radio-content">
                    <strong>{type.label}</strong>
                    <p>{type.description}</p>
                  </div>
                </label>
              ))}
            </div>
          </div>

          <div className="form-group">
            <label htmlFor="title">
              {selectedType?.label} Title *
            </label>
            <input
              id="title"
              type="text"
              value={formData.title}
              onChange={(e) => setFormData({...formData, title: e.target.value})}
              placeholder={selectedType?.placeholder}
              required
              maxLength={200}
            />
          </div>

          <div className="form-group">
            <label htmlFor="description">
              Detailed Description * ({charCount}/1000)
            </label>
            <textarea
              id="description"
              value={formData.description}
              onChange={handleDescriptionChange}
              placeholder="Provide a detailed description of what you're looking for, including specific technologies, skills, or outcomes you want to achieve..."
              required
              maxLength={1000}
              rows={4}
            />
          </div>

          <div className="form-group">
            <label htmlFor="justification">
              Business Justification *
            </label>
            <textarea
              id="justification"
              value={formData.business_justification}
              onChange={(e) => setFormData({...formData, business_justification: e.target.value})}
              placeholder="Explain how this training will benefit your work and the company. Include specific projects or initiatives where you'll apply this knowledge..."
              required
              maxLength={500}
              rows={3}
            />
            <small className="char-count">{formData.business_justification.length}/500</small>
          </div>

          <div className="form-actions">
            <button type="submit" disabled={isSubmitting} className="submit-btn">
              {isSubmitting ? 'Submitting...' : 'Submit Request'}
            </button>
            <button type="button" onClick={onClose} className="cancel-btn">
              Cancel
            </button>
          </div>
        </form>

        <div className="request-form-footer">
          <p><strong>What happens next?</strong></p>
          <ul>
            <li>Your request will be reviewed by the learning team</li>
            <li>Other employees can vote on your request to show support</li>
            <li>High-voted requests are prioritized for implementation</li>
            <li>You'll be notified when training is available</li>
          </ul>
        </div>
      </div>
    </div>
  );
}

export default RequestForm;
import React from 'react';

const PERSONAS = [
  { value: '', label: 'All Personas' },
  { value: 'Developer', label: 'Developer' },
  { value: 'Project Manager', label: 'Project Manager' },
  { value: 'Business Analyst', label: 'Business Analyst' },
  { value: 'Data Analyst', label: 'Data Analyst' },
  { value: 'Product Manager', label: 'Product Manager' },
  { value: 'HR Professional', label: 'HR Professional' },
  { value: 'Sales Professional', label: 'Sales Professional' },
  { value: 'Marketing Professional', label: 'Marketing Professional' },
  { value: 'Operations', label: 'Operations' },
  { value: 'Finance', label: 'Finance' },
  { value: 'Legal/Compliance', label: 'Legal/Compliance' }
];

function PersonaSelector({ selected, onChange }) {
  return (
    <div className="persona-selector">
      <label htmlFor="persona-select">Filter by Role:</label>
      <select 
        id="persona-select"
        value={selected} 
        onChange={(e) => onChange(e.target.value)}
        className="persona-dropdown"
      >
        {PERSONAS.map(persona => (
          <option key={persona.value} value={persona.value}>
            {persona.label}
          </option>
        ))}
      </select>
    </div>
  );
}

export default PersonaSelector;
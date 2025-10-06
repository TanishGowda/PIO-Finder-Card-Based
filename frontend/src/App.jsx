import { useState, useEffect } from 'react'
import axios from 'axios'
import './App.css'

function App() {
  const [issue, setIssue] = useState('')
  const [selectedState, setSelectedState] = useState('')
  const [states, setStates] = useState([])
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')
  const [showDisclaimer, setShowDisclaimer] = useState(true)

  const API_BASE_URL = 'http://localhost:8000'

  useEffect(() => {
    // Fetch states on component mount
    const fetchStates = async () => {
      try {
        const response = await axios.get(`${API_BASE_URL}/api/states`)
        setStates(response.data.states)
      } catch (err) {
        console.error('Error fetching states:', err)
        setError('Failed to load states. Please refresh the page.')
      }
    }
    fetchStates()
  }, [])

  const handleSubmit = async (e) => {
    e.preventDefault()
    
    if (!issue.trim()) {
      setError('Please enter your issue')
      return
    }
    
    if (!selectedState) {
      setError('Please select your state')
      return
    }

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await axios.post(`${API_BASE_URL}/api/analyze-issue`, {
        issue: issue,
        state: selectedState
      })
      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'An error occurred. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const handleReset = () => {
    setIssue('')
    setSelectedState('')
    setResult(null)
    setError('')
  }

  return (
    <div className="app">
      {/* Disclaimer Modal */}
      {showDisclaimer && (
        <div className="modal-overlay">
          <div className="modal-content">
            <button 
              className="modal-close" 
              onClick={() => setShowDisclaimer(false)}
              aria-label="Close disclaimer"
            >
              ×
            </button>
            
            <h2 className="modal-title disclaimer-title">Disclaimer !!!</h2>
            
            <div className="modal-body">
              <p className="disclaimer-text">
                This is a system which is completely AI based and is sometimes prone to making errors. 
                Please ensure to cross check the PIO address before filing the RTI.
              </p>
              
              <div className="contact-section">
                <p className="contact-intro">If you need any assistance in filing the RTI, please contact us at:</p>
                
                <div className="contact-details">
                  <div className="contact-item">
                    <span className="contact-label">Email:</span>
                    <a href="mailto:example@gmail.com" className="contact-value">admin@filemyrti.com</a>
                  </div>
                  <div className="contact-item">
                    <span className="contact-label">Phone no.:</span>
                    <a href="tel:0000000000" className="contact-value">+91 9911100589</a>
                  </div>
                </div>
              </div>
              
              <button 
                className="modal-btn-close"
                onClick={() => setShowDisclaimer(false)}
              >
                I Understand
              </button>
            </div>
          </div>
        </div>
      )}
      
      <header className="header">
        <div className="header-content">
          <div className="header-title">
            <img src="/final_logo.png" alt="PIO DOST" className="header-logo" />
            <h1>PIO DOST</h1>
          </div>
          <p className="subtitle">Find the right department to file your RTI application</p>
        </div>
      </header>

      <main className="main-content">
        <div className="container">
          <form onSubmit={handleSubmit} className="form-section">
            <div className="form-grid">
              <div className="state-section">
                <label htmlFor="state" className="label">
                  Select Your State
                </label>
                <div className="state-selector-container">
                  <select
                    id="state"
                    className="state-select"
                    value={selectedState}
                    onChange={(e) => setSelectedState(e.target.value)}
                    disabled={loading}
                  >
                    <option value="">-- Select State --</option>
                    {states.map((state) => (
                      <option key={state} value={state}>
                        {state}
                      </option>
                    ))}
                  </select>
                </div>

                <div className="info-box">
                  <h3>How it works</h3>
                  <ul>
                    <li>Describe your issue in detail</li>
                    <li>Select your state</li>
                    <li>Get the correct PIO details</li>
                    <li>File your RTI application</li>
                  </ul>
                </div>
              </div>

              <div className="issue-section">
                <label htmlFor="issue" className="label">
                  Describe Your Issue
                </label>
                <textarea
                  id="issue"
                  className="textarea"
                  rows="10"
                  placeholder="Example: I need information about the sanction of funds for construction of school building in my area..."
                  value={issue}
                  onChange={(e) => setIssue(e.target.value)}
                  disabled={loading}
                />
              </div>
            </div>

            {error && (
              <div className="error-message">
                ⚠️ {error}
              </div>
            )}

            <div className="button-group">
              <button
                type="submit"
                className="btn btn-primary"
                disabled={loading}
              >
                {loading ? (
                  <>
                    <span className="spinner"></span>
                    Analyzing...
                  </>
                ) : (
                  'Find Department'
                )}
              </button>
            </div>
          </form>

          {result && (
            <div className="results-section">
              {result.message ? (
                <div className="out-of-scope-message">
                  <div className="message-icon">ℹ️</div>
                  <p>{result.message}</p>
                </div>
              ) : (
                <div className="departments-grid">
                  <div className="department-column">
                    <h3 className="column-title">Central Ministry/Department</h3>
                    {result.central_department ? (
                      <>
                        <h4 className="dept-name">{result.central_department.name}</h4>
                        
                        <div className="dept-details">
                          <div className="detail-row">
                            <span className="detail-label">PIO Name:</span>
                            <span className="detail-value">{result.central_department.pio_name}</span>
                          </div>
                          
                          <div className="detail-row">
                            <span className="detail-label">PIO Address:</span>
                            <span className="detail-value">{result.central_department.address}</span>
                          </div>
                        </div>
                      </>
                    ) : (
                      <div className="no-dept-message">
                        <p>No Central Ministry/Department</p>
                      </div>
                    )}
                  </div>

                  <div className="department-column">
                    <h3 className="column-title">State Department</h3>
                    {result.state_department ? (
                      <>
                        <h4 className="dept-name">{result.state_department.name}</h4>
                        
                        <div className="dept-details">
                          <div className="detail-row">
                            <span className="detail-label">PIO Name:</span>
                            <span className="detail-value">{result.state_department.pio_name}</span>
                          </div>
                          
                          <div className="detail-row">
                            <span className="detail-label">PIO Address:</span>
                            <span className="detail-value">{result.state_department.address}</span>
                          </div>
                        </div>
                      </>
                    ) : (
                      <div className="no-dept-message">
                        <p>No State Ministry/Department</p>
                      </div>
                    )}
                  </div>
                </div>
              )}
            </div>
          )}
        </div>
      </main>

      <footer className="footer">
        <p>© 2025 FileMyRTI - A product of Ranazonai Technologies</p>
      </footer>
    </div>
  )
}

export default App


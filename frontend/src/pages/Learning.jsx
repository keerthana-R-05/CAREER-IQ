
import { useEffect, useState } from 'react'
import { BookOpen, ExternalLink } from 'lucide-react'
import { api } from '../services/api'

export default function Learning() {

  const [data, setData] = useState(null)
  const [error, setError] = useState('')

  const id = localStorage.getItem('careeriq_current_analysis')

  useEffect(() => {

    if (!id) {
      setError('Complete resume analysis first.')
      return
    }

    api(`/api/recommendations/${id}`)
      .then(setData)
      .catch(e => setError(e.message))

  }, [id])

  const learning = data?.learning || {}
  const resources = learning.resources || []
  const steps = learning.steps || []

  return (
    <>
      <div className="page-title-row">
        <div>
          <p className="eyebrow">PERSONALISED DEVELOPMENT</p>

          <h1>Learning centre</h1>

          <p className="muted">
            Learn the specific topics identified from your assessment
            and resume comparison.
          </p>
        </div>
      </div>

      {error && <div className="notice">{error}</div>}

      {data && (

        <>

          <div className="notice">
            Assessment-based weak topics are prioritised first.
            Resume gaps represent missing evidence, not confirmed lack of ability.
          </div>

          <h2>Topics to improve</h2>

          <div className="pill-row">
            {learning.skill_gaps?.map(skill => (
              <span className="pill" key={skill}>
                {skill}
              </span>
            ))}
          </div>

          <h2>Recommended lessons</h2>

          <div className="job-grid">

            {resources.map((resource, index) => (

              <article className="job-card" key={`${resource.topic}-${index}`}>

                <div className="job-icon">
                  <BookOpen />
                </div>

                <h3>{resource.topic}</h3>

                <p>
                  <strong>Skill:</strong> {resource.skill}
                </p>

                <p>
                  <strong>Lesson:</strong> {resource.title}
                </p>

                <p className="muted small">
                  Provider: {resource.provider}
                </p>

                <div className="pill-row">
                  <span className="pill">
                    {resource.priority}
                  </span>

                  <span className="pill">
                    {resource.source}
                  </span>
                </div>

                <p className="muted small">
                  {resource.reason}
                </p>

                <a
                  className="inline-link"
                  href={resource.url}
                  target="_blank"
                  rel="noreferrer"
                >
                  Open recommended lesson
                  <ExternalLink size={15} />
                </a>

              </article>

            ))}

          </div>

          {!resources.length && (
            <div className="notice">
              No configured learning resources were identified.
              Complete the technical assessment or review your target-role requirements.
            </div>
          )}

          <h2>Your learning roadmap</h2>

          <div className="roadmap-list">

            {steps.map((step, index) => (

              <article
                className="roadmap-step"
                key={`${step.skill}-${index}`}
              >

                <div className="roadmap-number">
                  {step.order}
                </div>

                <div className="roadmap-content">

                  <div className="roadmap-heading">
                    <h4>{step.topic || step.skill}</h4>
                    <span className="pill">
                      {step.priority}
                    </span>
                  </div>

                  <p className="muted small">
                    {step.status}
                  </p>

                  <p>{step.why}</p>

                  <p>
                    <strong>What to do:</strong> {step.action}
                  </p>

                </div>

              </article>

            ))}

          </div>

        </>

      )}
    </>
  )
}

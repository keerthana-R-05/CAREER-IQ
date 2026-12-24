<<<<<<< HEAD
import { useEffect, useState } from 'react'
import { BookOpen, ExternalLink, GraduationCap, RefreshCw, Target } from 'lucide-react'
import { api } from '../services/api'

export default function Learning() {
  const [data, setData] = useState(null)
  const [error, setError] = useState('')
  const id = localStorage.getItem('careeriq_current_analysis')

  useEffect(() => {
=======

import { useEffect, useState } from 'react'
import { BookOpen, ExternalLink } from 'lucide-react'
import { api } from '../services/api'

export default function Learning() {

  const [data, setData] = useState(null)
  const [error, setError] = useState('')

  const id = localStorage.getItem('careeriq_current_analysis')

  useEffect(() => {

>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
    if (!id) {
      setError('Complete resume analysis first.')
      return
    }
<<<<<<< HEAD
    api(`/api/recommendations/${id}`)
      .then(setData)
      .catch(e => setError(e.message))
  }, [id])

  const learning = data?.learning || {}
  const groups = learning.learning_groups || []
  const phases = learning.roadmap_phases || []
=======

    api(`/api/recommendations/${id}`)
      .then(setData)
      .catch(e => setError(e.message))

  }, [id])

  const learning = data?.learning || {}
  const resources = learning.resources || []
  const steps = learning.steps || []
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8

  return (
    <>
      <div className="page-title-row">
        <div>
          <p className="eyebrow">PERSONALISED DEVELOPMENT</p>
<<<<<<< HEAD
          <h1>Learning centre</h1>
          <p className="muted">Topic-specific learning recommendations based on your submitted technical assessment.</p>
=======

          <h1>Learning centre</h1>

          <p className="muted">
            Learn the specific topics identified from your assessment
            and resume comparison.
          </p>
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
        </div>
      </div>

      {error && <div className="notice">{error}</div>}
<<<<<<< HEAD
      {!data && !error && <div className="loading">Loading your learning recommendations…</div>}

      {data && (
        <>
          <div className="notice">{learning.note}</div>

          <h2>Topics to improve</h2>
          {groups.length ? (
            <div className="dashboard-grid">
              {groups.map(group => (
                <section className="form-card" key={group.skill}>
                  <h3>{group.skill}</h3>
                  <p className="muted small">{group.summary}</p>
                  <ul>
                    {group.topics.map(topic => (
                      <li key={topic.assessment_topic}>{topic.topic}</li>
                    ))}
                  </ul>
                </section>
              ))}
            </div>
          ) : (
            <div className="notice">{learning.assessment_gaps?.length ? 'Your weak topics do not yet have curated learning links.' : 'No weak technical MCQ topics were recorded. Complete the technical assessment to receive topic-specific recommendations.'}</div>
          )}

          <h2>Recommended learning resources</h2>
          {groups.length ? (
            <div className="job-grid">
              {groups.map(group => (
                <article className="job-card" key={`resource-${group.skill}`}>
                  <div className="job-icon"><BookOpen /></div>
                  <h3>{group.skill} learning</h3>
                  <p className="muted small">Curated resources for the topics identified as weak in your assessment.</p>
                  {group.topics.map(topic => (
                    <div className="recent-item" key={topic.assessment_topic}>
                      <div>
                        <strong>{topic.topic}</strong>
                        <p className="muted small">{topic.provider} · {topic.title}</p>
                        <a className="inline-link" href={topic.url} target="_blank" rel="noreferrer">Open this topic <ExternalLink size={14} /></a>
                      </div>
                    </div>
                  ))}
                </article>
              ))}
            </div>
          ) : (
            <p className="muted">Recommended lessons will appear here when an assessment topic needs improvement.</p>
          )}

          <h2>Your learning roadmap</h2>
          <p className="muted small">Follow these stages for the weak topics above. The roadmap avoids listing the same topic repeatedly.</p>
          <div className="roadmap-list">
            {phases.map((phase, index) => {
              const Icon = [BookOpen, Target, RefreshCw][index] || GraduationCap
              return (
                <article className="roadmap-step" key={phase.title}>
                  <div className="roadmap-number">{index + 1}</div>
                  <div className="roadmap-content">
                    <div className="roadmap-heading"><h4>{phase.title}</h4></div>
                    <p>{phase.description}</p>
                  </div>
                  <Icon size={20} />
                </article>
              )
            })}
          </div>

          {learning.resume_only_gaps?.length > 0 && (
            <section className="form-card">
              <h3>Skills not evidenced in your resume</h3>
              <p className="muted small">These are resume evidence gaps, not confirmed weaknesses. They do not generate assessment lessons.</p>
              <div className="pill-row">{learning.resume_only_gaps.map(skill => <span className="pill" key={skill}>{skill}</span>)}</div>
            </section>
          )}
        </>
=======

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

>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
      )}
    </>
  )
}

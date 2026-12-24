import { useEffect, useState } from 'react'
import { BookOpen, ExternalLink, GraduationCap, RefreshCw, Target } from 'lucide-react'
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
  const groups = learning.learning_groups || []
  const phases = learning.roadmap_phases || []

  return (
    <>
      <div className="page-title-row">
        <div>
          <p className="eyebrow">PERSONALISED DEVELOPMENT</p>
          <h1>Learning centre</h1>
          <p className="muted">Topic-specific learning recommendations based on your submitted technical assessment.</p>
        </div>
      </div>

      {error && <div className="notice">{error}</div>}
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
      )}
    </>
  )
}

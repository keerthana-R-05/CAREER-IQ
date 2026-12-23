
import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import {
  UploadCloud,
  Sparkles,
  Target,
  CheckCircle2,
  AlertTriangle
} from 'lucide-react'

import { api } from '../services/api'

const ROLES = [
  'Python Developer',
  'Java Developer',
  'Frontend Developer',
  'Data Analyst',
  'QA Automation Engineer'
]

export default function ResumeAnalysis() {

  const [role, setRole] = useState('Data Analyst')
  const [jd, setJd] = useState('')
  const [resume, setResume] = useState('')
  const [file, setFile] = useState(null)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState('')
  const [analysis, setAnalysis] = useState(null)

  const navigate = useNavigate()

  async function runAnalysis() {

    setBusy(true)
    setError('')

    try {

      let data

      if (file) {

        const fd = new FormData()

        fd.append('file', file)
        fd.append('mode', 'target')
        fd.append('target_role', role)
        fd.append('job_description', jd)

        data = await api('/api/analyses/upload', {
          method: 'POST',
          body: fd
        })

      } else {

        data = await api('/api/analyses', {
          method: 'POST',
          body: JSON.stringify({
            mode: 'target',
            target_role: role,
            job_description: jd,
            resume_text: resume
          })
        })
      }

      localStorage.setItem(
        'careeriq_current_analysis',
        data.id
      )

      setAnalysis(data)

    } catch (err) {

      setError(err.message)

    } finally {

      setBusy(false)
    }
  }

  async function submit(e) {
    e.preventDefault()
    await runAnalysis()
  }

  const req = analysis?.requirements || {}

  return (
    <>
      <div className="page-title-row">
        <div>
          <p className="eyebrow">CANDIDATE PROFILE</p>
          <h1>Resume analysis</h1>
          <p className="muted">
            Compare your resume with the requirements of your target job.
          </p>
        </div>
      </div>

      {!analysis ? (

        <form className="form-card" onSubmit={submit}>

          <h2>Target Job Analysis</h2>

          <label>
            Target job role

            <select
              value={role}
              onChange={e => setRole(e.target.value)}
            >
              {ROLES.map(item => (
                <option key={item}>{item}</option>
              ))}
            </select>
          </label>

          <label>
            Job description
            <span className="optional">Optional</span>

            <textarea
              rows="6"
              value={jd}
              onChange={e => setJd(e.target.value)}
              placeholder="Paste the job description here. CareerIQ will extract the skills required for this job."
            />
          </label>

          <div className="upload-zone">
            <UploadCloud size={28} />

            <strong>
              {file ? file.name : 'Upload your resume'}
            </strong>

            <span>PDF, DOCX or TXT</span>

            <input
              type="file"
              accept=".pdf,.docx,.txt"
              onChange={e => setFile(e.target.files?.[0] || null)}
            />
          </div>

          <div className="or-divider">
            <span>OR PASTE RESUME TEXT</span>
          </div>

          <label>
            Resume content

            <textarea
              rows="7"
              value={resume}
              onChange={e => setResume(e.target.value)}
              placeholder="Paste your resume text here..."
            />
          </label>

          {error && <div className="error">{error}</div>}

          <button
            className="primary-btn"
            disabled={busy || (!file && !resume.trim())}
          >
            {busy ? 'Analysing profile...' : 'Analyse my resume'}
            <Sparkles size={17} />
          </button>

        </form>

      ) : (

        <section className="form-card">

          <div className="question-meta">
            <span>PROFILE ANALYSIS COMPLETE</span>
            <CheckCircle2 color="green" />
          </div>

          <h2>{req.target_role}</h2>

          <p className="muted">{req.message}</p>

          {req.jd_target_mismatch && (
            <div className="notice">
              <AlertTriangle size={18} />
              The job description may describe a different role:
              {' '}{req.jd_detected_role}.
              Please review the selected target.
            </div>
          )}

          <h3>Resume skills detected</h3>

          <div className="pill-row">
            {(analysis.profile?.skills || []).map(skill => (
              <span className="pill" key={skill}>
                {skill}
              </span>
            ))}
          </div>

          <h3>Expected skills</h3>

          <div className="pill-row">
            {(req.required_skills || []).map(skill => (
              <span className="pill" key={skill}>
                {skill}
              </span>
            ))}
          </div>

          <h3>Matched skills</h3>

          <div className="pill-row">
            {(req.resume_matched_skills || []).map(skill => (
              <span className="pill" key={skill}>
                {skill}
              </span>
            ))}
          </div>

          <h3>Skills not found in resume</h3>

          <div className="pill-row">
            {(req.resume_skill_gaps || []).map(skill => (
              <span className="pill" key={skill}>
                {skill}
              </span>
            ))}
          </div>

          <h3>Additional resume skills</h3>

          <div className="pill-row">
            {(req.additional_resume_skills || []).map(skill => (
              <span className="pill" key={skill}>
                {skill}
              </span>
            ))}
          </div>

          <div className="notice">
            <strong>Resume-to-job match: </strong>
            {req.match_percentage === null
              ? 'Not enough skill information'
              : `${req.match_percentage}%`}
          </div>

          <p className="muted small">
            A missing resume keyword means missing evidence, not proof
            that you do not know the skill.
          </p>

          <button
            className="primary-btn"
            onClick={() => navigate('/assessments', {
              state: { analysis }
            })}
          >
            Continue to technical assessment
          </button>

          <button
            className="secondary-btn"
            onClick={() => setAnalysis(null)}
          >
            Edit resume / target
          </button>

        </section>
      )}
    </>
  )
}

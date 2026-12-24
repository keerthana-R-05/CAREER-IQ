<<<<<<< HEAD
=======

>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
import { useEffect, useState } from 'react'
import { BriefcaseBusiness, MapPin, ExternalLink } from 'lucide-react'
import { api } from '../services/api'

export default function Jobs() {
<<<<<<< HEAD
  const [result, setResult] = useState(null)
  const [portals, setPortals] = useState([])
=======

  const [result, setResult] = useState(null)
  const [items, setItems] = useState([])
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
  const [role, setRole] = useState('')
  const [location, setLocation] = useState('Chennai')
  const [tier, setTier] = useState('fresher')
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
<<<<<<< HEAD
=======

>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
  const id = localStorage.getItem('careeriq_current_analysis')

  useEffect(() => {
    if (!id) {
      setError('Complete resume analysis first.')
      return
    }
<<<<<<< HEAD
    api(`/api/results/${id}`)
      .then(data => {
        setResult(data)
        setRole(data.target_role || data.detected_role || 'Data Analyst')
        setTier(data.experience_tier === '1-3' ? '1-3' : 'fresher')
      })
      .catch(e => setError(e.message))
  }, [id])

  async function searchJobs() {
    if (!result || !role.trim()) return
    setBusy(true)
    setError('')
    try {
      const skills = (result.profile?.skills || []).join(',')
      const params = new URLSearchParams({ role, skills, experience_tier: tier, location })
      const response = await api(`/api/catalog/jobs?${params.toString()}`)
      setPortals(response.portals || [])
=======

    api(`/api/results/${id}`)
      .then(data => {
        setResult(data)

        setRole(data.target_role || 'Data Analyst')

        setTier(
          data.experience_tier === '1-3'
            ? '1-3'
            : 'fresher'
        )
      })
      .catch(e => setError(e.message))

  }, [id])

  async function searchJobs() {

    if (!result) return

    setBusy(true)
    setError('')

    try {

      const skills = (result.profile?.skills || []).join(',')

      const params = new URLSearchParams({
        role,
        skills,
        experience_tier: tier,
        location
      })

      const data = await api(
        `/api/catalog/jobs?${params.toString()}`
      )

      setItems(data.items || [])

>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
    } catch (e) {
      setError(e.message)
    } finally {
      setBusy(false)
    }
  }

  useEffect(() => {
<<<<<<< HEAD
    if (result && role) searchJobs()
    // Automatically refresh when the recommended role changes.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [result, role])

  const recommendedRoles = result?.career_recommendations || []
  const roleOptions = recommendedRoles.length
    ? recommendedRoles
    : [{ role: result?.target_role || 'Data Analyst' }]
=======
    if (result) searchJobs()
  }, [result])

  const recommendedRoles = result?.career_recommendations || []
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8

  return (
    <>
      <div className="page-title-row">
        <div>
          <p className="eyebrow">OPPORTUNITIES</p>
          <h1>Jobs matched to your skills</h1>
<<<<<<< HEAD
          <p className="muted">Explore different job platforms using your selected role, experience and preferred location.</p>
=======
          <p className="muted">
            Discover external job searches based on your resume and experience.
          </p>
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
        </div>
      </div>

      {error && <div className="notice">{error}</div>}

      {result && (
        <>
          <section className="form-card">
<<<<<<< HEAD
            <h2>Personalise your job search</h2>
            <label>
              Recommended job role
              <select value={role} onChange={e => setRole(e.target.value)}>
                {roleOptions.map(item => <option key={item.role} value={item.role}>{item.role}</option>)}
              </select>
            </label>
            <label>
              Experience level
              <select value={tier} onChange={e => setTier(e.target.value)}>
                <option value="fresher">Fresh Graduate (0–1 year)</option>
                <option value="1-3">1–3 Years Experience</option>
              </select>
            </label>
            <label>
              Preferred location
              <input value={location} onChange={e => setLocation(e.target.value)} placeholder="Enter city or location" />
            </label>
            <button className="primary-btn" onClick={searchJobs} disabled={busy || !role.trim()}>
              {busy ? 'Updating job links…' : 'Find matching jobs'}
            </button>
          </section>

          <div className="notice">
            These links open external job-platform searches. They use your selected role, experience level and location; individual vacancies and eligibility are verified on each platform.
          </div>

          <h2>Recommended job portals</h2>
          <div className="job-grid">
            {portals.map(portal => (
              <article className="job-card" key={portal.name}>
                <div className="job-icon"><BriefcaseBusiness /></div>
                <h3>{portal.name}</h3>
                <p>{portal.description}</p>
                <small><MapPin size={14} /> {location || 'Location not selected'}</small>
                <p className="muted small">{tier === 'fresher' ? 'Fresher / entry-level' : '1–3 years experience'}</p>
                <a className="inline-link" href={portal.url} target="_blank" rel="noreferrer">
                  Search on {portal.name} <ExternalLink size={15} />
                </a>
              </article>
            ))}
          </div>
          {!portals.length && !busy && <p className="muted">Choose your filters and select Find matching jobs to generate job portal links.</p>}
=======

            <h2>Personalise your job search</h2>

            <label>
              Recommended job role

              <select
                value={role}
                onChange={e => setRole(e.target.value)}
              >
                {recommendedRoles.map(item => (
                  <option key={item.role} value={item.role}>
                    {item.role}
                  </option>
                ))}
              </select>
            </label>

            <label>
              Experience level

              <select
                value={tier}
                onChange={e => setTier(e.target.value)}
              >
                <option value="fresher">
                  Fresh Graduate (0–1 year)
                </option>

                <option value="1-3">
                  1–3 Years Experience
                </option>
              </select>
            </label>

            <label>
              Preferred location

              <input
                value={location}
                onChange={e => setLocation(e.target.value)}
                placeholder="Enter city"
              />
            </label>

            <button
              className="primary-btn"
              onClick={searchJobs}
              disabled={busy}
            >
              {busy ? 'Searching...' : 'Find matching jobs'}
            </button>

          </section>

          <div className="notice">
            Search filters use your resume skills, selected role,
            experience level and preferred location. LinkedIn opens
            external search results; vacancies are not individually verified.
          </div>

          <div className="job-grid">

            {items.map(job => (

              <article className="job-card" key={job.id}>

                <div className="job-icon">
                  <BriefcaseBusiness />
                </div>

                <h3>{job.title}</h3>

                <p>
                  {job.matching_skills.length
                    ? `Resume skill matches: ${job.matching_skills.join(', ')}`
                    : 'Review the job requirements against your profile.'}
                </p>

                <small>
                  <MapPin size={14} /> {job.location}
                </small>

                <p className="muted small">
                  {job.type}
                </p>

                <div className="pill-row">
                  {job.skills.map(skill => (
                    <span className="pill" key={skill}>
                      {skill}
                    </span>
                  ))}
                </div>

                <a
                  className="inline-link"
                  href={job.search_url}
                  target="_blank"
                  rel="noreferrer"
                >
                  Find current vacancies <ExternalLink size={15} />
                </a>

              </article>

            ))}

          </div>

          {!items.length && (
            <p className="muted">
              No configured searches are available for this role yet.
            </p>
          )}

>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
        </>
      )}
    </>
  )
}

<<<<<<< HEAD

import { useEffect, useState } from 'react'
import {
  FileText,
  Target,
  Award,
  TrendingUp,
  ArrowRight,
  Sparkles
} from 'lucide-react'

=======
import { useEffect, useState } from 'react'
import { FileText, Target, Award, TrendingUp, ArrowRight, Sparkles } from 'lucide-react'
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
import { Link } from 'react-router-dom'
import StatCard from '../components/common/StatCard'
import Panel from '../components/common/Panel'
import { api } from '../services/api'
<<<<<<< HEAD

export default function Dashboard() {
  const [analyses, setAnalyses] = useState([])
  const [stats, setStats] = useState({
    total_assessments: 0,
    readiness_score: null,
    progress_percent: 0,
    assessed_analyses: 0,
    total_analyses: 0
  })

  const [error, setError] = useState('')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    let active = true

    async function loadDashboard() {
      try {
        const [analysisData, dashboardData] = await Promise.all([
          api('/api/analyses'),
          api('/api/analyses/dashboard')
        ])

        if (!active) return

        setAnalyses(analysisData)
        setStats(dashboardData)
        setError('')
      } catch (e) {
        if (active) {
          setError(e.message)
        }
      } finally {
        if (active) {
          setLoading(false)
        }
      }
    }

    loadDashboard()

    return () => {
      active = false
    }
  }, [])

  const readiness = stats.readiness_score !== null &&
    stats.readiness_score !== undefined
    ? `${stats.readiness_score}%`
    : '—'

  const readinessCaption = stats.readiness_score !== null &&
    stats.readiness_score !== undefined
    ? 'Latest technical MCQ score'
    : 'Available after assessment'

  const progress = `${stats.progress_percent}%`

  return (
    <>
      <div className="page-title-row">
        <div>
          <p className="eyebrow">OVERVIEW</p>
          <h1>Your career workspace</h1>
          <p className="muted">
            A clearer view of where you are and what to do next.
          </p>
        </div>

        <Link className="primary-btn" to="/resume">
          <Sparkles size={17} />
          Start new analysis
        </Link>
      </div>

      {error && (
        <p className="error">{error}</p>
      )}

      <div className="stats-grid">
        <StatCard
          label="Analyses"
          value={loading ? '...' : analyses.length}
          caption="Resume profiles created"
          icon={FileText}
        />

        <StatCard
          label="Assessments"
          value={
            loading
              ? '...'
              : stats.total_assessments
          }
          caption={
            `${stats.assessed_analyses} of ${stats.total_analyses} analyses assessed`
          }
          icon={Target}
        />

        <StatCard
          label="Readiness"
          value={loading ? '...' : readiness}
          caption={readinessCaption}
          icon={Award}
        />

        <StatCard
          label="Progress"
          value={loading ? '...' : progress}
          caption={
            `${stats.assessed_analyses} of ${stats.total_analyses} analyses completed`
          }
          icon={TrendingUp}
        />
      </div>

      <div className="dashboard-grid">
        <Panel title="Get started">
          <div className="start-card">
            <div className="start-icon">
              <Sparkles />
            </div>

            <h2>Discover your career direction</h2>

            <p>
              Upload your resume, choose a target role or explore
              suitable career options.
            </p>

            <Link
              to="/resume"
              className="inline-link"
            >
              Begin resume analysis
              <ArrowRight size={16} />
            </Link>
          </div>
        </Panel>

        <Panel title="Recent analyses">
          <div className="recent-list">
            {analyses.length === 0 && !loading ? (
              <p className="muted">
                No analyses yet. Your completed resume analyses
                will appear here.
              </p>
            ) : (
              analyses.map(a => (
                <div
                  className="recent-item"
                  key={a.id}
                >
                  <div className="recent-icon">
                    <FileText />
                  </div>

                  <div>
                    <strong>
                      {a.target_role || 'Career Discovery'}
                    </strong>

                    <small>
                      {a.detected_role} ·{' '}
                      {new Date(a.created_at).toLocaleDateString()}
                    </small>
                  </div>

                  <Link to="/results">
                    View
                  </Link>
                </div>
              ))
            )}
          </div>
        </Panel>
      </div>
    </>
  )
=======
export default function Dashboard(){
 const [analyses,setAnalyses]=useState([]),[error,setError]=useState('')
 useEffect(()=>{api('/api/analyses').then(setAnalyses).catch(e=>setError(e.message))},[])
 return <><div className="page-title-row"><div><p className="eyebrow">OVERVIEW</p><h1>Your career workspace</h1><p className="muted">A clearer view of where you are and what to do next.</p></div><Link className="primary-btn" to="/resume"><Sparkles size={17}/> Start new analysis</Link></div>
 <div className="stats-grid"><StatCard label="Analyses" value={analyses.length} caption="Resume profiles created" icon={FileText}/><StatCard label="Assessments" value="—" caption="Complete an assessment" icon={Target}/><StatCard label="Readiness" value="—" caption="Available after assessment" icon={Award}/><StatCard label="Progress" value="Track" caption="Reassess to measure growth" icon={TrendingUp}/></div>
 <div className="dashboard-grid"><Panel title="Get started"><div className="start-card"><div className="start-icon"><Sparkles/></div><h2>Discover your career direction</h2><p>Upload your resume, choose a target role or explore suitable career options.</p><Link to="/resume" className="inline-link">Begin resume analysis <ArrowRight size={16}/></Link></div></Panel><Panel title="Recent analyses"><div className="recent-list">{error&&<p className="error">{error}</p>}{analyses.length===0?<p className="muted">No analyses yet. Your completed resume analyses will appear here.</p>:analyses.map(a=><div className="recent-item" key={a.id}><div className="recent-icon"><FileText/></div><div><strong>{a.target_role||'Career Discovery'}</strong><small>{a.detected_role} · {new Date(a.created_at).toLocaleDateString()}</small></div><Link to="/results">View</Link></div>)}</div></Panel></div></>
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
}

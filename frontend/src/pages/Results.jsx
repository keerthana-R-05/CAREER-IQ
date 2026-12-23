import {useEffect,useState} from 'react'
import {api} from '../services/api'
import Panel from '../components/common/Panel'
import {PieChart,Pie,Cell,Tooltip,ResponsiveContainer,Legend} from 'recharts'

export default function Results(){
 const [data,setData]=useState(null),[err,setErr]=useState('')
 const id=localStorage.getItem('careeriq_current_analysis')
 useEffect(()=>{if(id)api(`/api/results/${id}`).then(setData).catch(e=>setErr(e.message));else setErr('No analysis selected. Start with Resume Analysis.')},[id])
 if(err)return <div className="notice">{err}</div>
 if(!data)return <div className="loading">Loading your results…</div>
 const req=data.requirements||{},matched=req.resume_matched_skills||[],gaps=req.resume_skill_gaps||[]
 const chartData=[{name:'Mentioned in resume',value:matched.length},{name:'Not found in resume',value:gaps.length}].filter(x=>x.value>0)
 const score=data.readiness_score,assessment=data.assessment,learning=data.learning||{}
 return <>
  <div className="page-title-row"><div><p className="eyebrow">YOUR CAREER REPORT · STEP 4</p><h1>My Results & Career Roadmap</h1><p className="muted">Target role: {data.target_role}</p></div></div>
  <div className="result-hero"><div><span>Technical MCQ score</span><strong>{score===null?'Not assessed':`${score}%`}</strong><p>{data.readiness_note}</p></div><div className="result-ring">{score===null?`${data.assessment_completion_percent||0}%`:score+'%'}</div></div>
  <div className="dashboard-grid">
   <Panel title="Resume vs target-role skills"><div className="chart-box"><ResponsiveContainer width="100%" height={250}><PieChart><Pie data={chartData.length?chartData:[{name:'No configured skills',value:1}]} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={82} label>{chartData.map((x,i)=><Cell key={x.name} fill={i===0?'#7257e8':'#d9d5e8'}/>)}</Pie><Tooltip/><Legend/></PieChart></ResponsiveContainer></div><p className="muted small">This chart shows which target-role skills were mentioned in your resume. It is not a proficiency score.</p><div className="pill-row">{matched.map(s=><span className="pill" key={s}>Found: {s}</span>)}{gaps.map(s=><span className="pill" key={s}>Not found: {s}</span>)}</div></Panel>
   <Panel title="Assessment summary"><div className="recent-list"><div className="recent-item"><strong>Technical MCQs</strong><span>{assessment?`${assessment.correct}/${assessment.total} correct`:'Not completed'}</span></div><div className="recent-item"><strong>Coding & debugging</strong><span>{assessment?.coding_debug_submitted===2?'Submitted for review':'Not completed'}</span></div><div className="recent-item"><strong>Language assessment</strong><span>{data.language_completed?'Completed':'Not completed / skipped'}</span></div>{data.language_assessment&&<p className="muted small">{data.language_assessment.language}: {data.language_assessment.evaluation.assessment_scope}</p>}{assessment&&<p className="muted small">{assessment.note}</p>}</div></Panel>
  </div>
  <Panel title={`How to achieve your target role – ${data.target_role}`}>
   <p className="muted">Your roadmap combines resume evidence and your MCQ performance. Follow the steps in priority order, practise, build proof through projects and reassess.</p>
   <div className="notice">{learning.note||'Resume gaps indicate missing evidence, not confirmed lack of ability.'}</div>
   <div className="roadmap-list">{(learning.steps||[]).map((step,i)=><article className="roadmap-step" key={`${step.skill}-${i}`}><div className="roadmap-number">{step.order||i+1}</div><div className="roadmap-content"><div className="roadmap-heading"><h4>{step.skill}</h4><span className="pill">{step.priority}</span></div><p className="muted small">{step.status}</p><p>{step.why}</p><p><strong>What to do:</strong> {step.action}</p>{step.resource&&<a className="inline-link" href={step.resource.url} target="_blank" rel="noreferrer">Learn {step.skill} · {step.resource.provider} ↗</a>}</div></article>)}</div>
  </Panel>
  <Panel title="Skills to focus on"><div className="pill-row">{(learning.skill_gaps||gaps).length?(learning.skill_gaps||gaps).map(s=><span className="pill" key={s}>{s}</span>):<span className="muted">No priority gaps were identified from the available evidence.</span>}</div><p className="muted small">Strong MCQ topics: {(learning.strong_assessed_skills||[]).join(', ')||'Complete the technical assessment to identify demonstrated strengths.'}</p></Panel>
 <Panel title="Career recommendations">
  <div className="recent-list">
    {(data.career_recommendations || []).map((r, i) => (
      <div className="recent-item" key={i}>
        <div>
          <strong>{r.role}</strong>

          {r.is_selected_target && (
            <span className="pill">Selected target</span>
          )}

          <p className="muted small">{r.reason}</p>

          {r.match_percentage !== null &&
            r.match_percentage !== undefined && (
              <p className="muted small">
                Resume skill coverage: {r.match_percentage}%
              </p>
            )}

          {r.matched_skills?.length > 0 && (
            <p className="muted small">
              Skills found: {r.matched_skills.join(', ')}
            </p>
          )}
        </div>
      </div>
    ))}
    </div>
 </Panel>
 </>
}
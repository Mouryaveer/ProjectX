import { useState } from 'react'
import UploadSection from '../components/UploadSection'
import RiskDashboard from '../components/RiskDashboard'
import ClauseViewer from '../components/ClauseViewer'
import SearchBar from '../components/SearchBar'
import ComparisonView from '../components/ComparisonView'
import api, { setToken } from '../services/api'

const SAMPLE_LOGIN = { username: 'demo', password: 'demo12345' }

export default function App() {
  const [documentId, setDocumentId] = useState(null)
  const [clauses, setClauses] = useState([])
  const [summary, setSummary] = useState('Upload and analyze a contract to start.')
  const [recommendations, setRecommendations] = useState([])
  const [compareResult, setCompareResult] = useState(null)

  const auth = async () => {
    try {
      const reg = await api.post('/auth/register', SAMPLE_LOGIN)
      setToken(reg.data.access_token)
    } catch {
      const body = new URLSearchParams()
      body.append('username', SAMPLE_LOGIN.username)
      body.append('password', SAMPLE_LOGIN.password)
      const login = await api.post('/auth/login', body)
      setToken(login.data.access_token)
    }
  }

  const handleUpload = async (file) => {
    await auth()
    const form = new FormData()
    form.append('file', file)
    const res = await api.post('/upload', form)
    setDocumentId(res.data.document_id)
    const analyzed = await api.post('/analyze', { document_id: res.data.document_id })
    setClauses(analyzed.data.clauses)
    setSummary(analyzed.data.summary)
    setRecommendations(analyzed.data.recommendations)
  }

  const handleSearch = async (query) => {
    if (!documentId) return
    const res = await api.post('/search', { document_id: documentId, query })
    setClauses(res.data.matches)
  }

  const handleCompare = async (templateText) => {
    if (!documentId) return
    const res = await api.post('/compare', { document_id: documentId, template_text: templateText })
    setCompareResult(res.data)
  }

  return (
    <div className="min-h-screen bg-slate-950 text-white p-6">
      <h1 className="text-3xl font-bold mb-1">Smart Legal Document Analyzer</h1>
      <p className="text-slate-400 mb-6">AI agents + algorithms for legal risk intelligence</p>

      <div className="grid md:grid-cols-2 gap-4">
        <UploadSection onUpload={handleUpload} />
        <SearchBar onSearch={handleSearch} />
        <RiskDashboard clauses={clauses} />
        <ComparisonView onCompare={handleCompare} compareResult={compareResult} />
      </div>

      <div className="mt-4">
        <div className="rounded-xl bg-slate-900 p-4 border border-slate-700 mb-4">
          <h2 className="text-xl font-semibold">AI Summary</h2>
          <p className="text-slate-300 mt-1">{summary}</p>
          <ul className="list-disc pl-6 mt-2 text-slate-200">
            {recommendations.map((r) => (
              <li key={r}>{r}</li>
            ))}
          </ul>
        </div>
        <ClauseViewer clauses={clauses} />
      </div>
    </div>
  )
}

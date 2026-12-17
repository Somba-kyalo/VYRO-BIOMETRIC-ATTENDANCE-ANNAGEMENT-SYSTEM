import { useEffect, useState } from 'react'
import './App.css'

type Summary = {
  total_employees: number
  clocked_in: number
  clocked_out: number
  absent: number
}

type User = {
  username: string
  role: string
  organization_id: number | null
}

const API = 'http://127.0.0.1:8001/api/v1'

function App() {
  const [token, setToken] = useState(localStorage.getItem('vyro_access') || '')
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [user, setUser] = useState<User | null>(null)
  const [summary, setSummary] = useState<Summary>({
    total_employees: 0,
    clocked_in: 0,
    clocked_out: 0,
    absent: 0,
  })

  useEffect(() => {
    if (!token) return
    fetch(`${API}/users/me/`, { headers: { Authorization: `Bearer ${token}` } })
      .then(async (response) => {
        if (!response.ok) throw new Error('Session expired')
        setUser(await response.json())
      })
      .catch(() => logout())

    fetch(`${API}/attendance/summary/`, { headers: { Authorization: `Bearer ${token}` } })
      .then((response) => (response.ok ? response.json() : null))
      .then((data) => data && setSummary(data))
      .catch(() => setError('Unable to load attendance data'))
  }, [token])

  async function login(event: React.FormEvent) {
    event.preventDefault()
    setError('')
    const response = await fetch(`${API}/auth/token/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username, password }),
    })
    if (!response.ok) {
      setError('Incorrect username or password')
      return
    }
    const data = await response.json()
    localStorage.setItem('vyro_access', data.access)
    localStorage.setItem('vyro_refresh', data.refresh)
    setToken(data.access)
  }

  function logout() {
    localStorage.removeItem('vyro_access')
    localStorage.removeItem('vyro_refresh')
    setToken('')
    setUser(null)
  }

  if (!token) {
    return (
      <main className="login-shell">
        <section className="login-brand">
          <div className="brand-mark">V</div>
          <div>
            <h1>VYRO</h1>
            <p>One Workforce. One Platform. Complete Visibility.</p>
          </div>
        </section>
        <section className="login-card">
          <p className="eyebrow">WORKFORCE INTELLIGENCE</p>
          <h2>Welcome back</h2>
          <p className="login-copy">Sign in to monitor your workforce.</p>
          <form onSubmit={login}>
            <label>Username<input value={username} onChange={(e) => setUsername(e.target.value)} required /></label>
            <label>Password<input type="password" value={password} onChange={(e) => setPassword(e.target.value)} required /></label>
            {error && <p className="form-error">{error}</p>}
            <button type="submit">Sign in</button>
          </form>
        </section>
      </main>
    )
  }

  const cards = [
    ['Total employees', summary.total_employees, 'navy'],
    ['Clocked in', summary.clocked_in, 'blue'],
    ['Clocked out', summary.clocked_out, 'green'],
    ['Absent', summary.absent, 'red'],
  ] as const

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-mark small">V</div>
          <strong>VYRO</strong>
        </div>
        <nav>
          <button className="active"><span>⌂</span> Overview</button>
          <button><span>♙</span> Employees</button>
          <button><span>◷</span> Attendance</button>
          <button><span>▦</span> Schedules</button>
          <button><span>✓</span> Leave</button>
          <button><span>⌁</span> Reports</button>
        </nav>
        <button className="logout" onClick={logout}>Sign out</button>
      </aside>

      <main className="dashboard">
        <header>
          <div>
            <p className="eyebrow">OPERATIONS</p>
            <h1>Workforce overview</h1>
          </div>
          <div className="profile">
            <div className="avatar">{user?.username.slice(0, 2).toUpperCase() || 'VY'}</div>
            <div><strong>{user?.username || 'User'}</strong><span>{user?.role.replaceAll('_', ' ')}</span></div>
          </div>
        </header>

        {error && <p className="form-error dashboard-error">{error}</p>}

        <section className="metric-grid">
          {cards.map(([label, value, tone]) => (
            <article className="metric-card" key={label}>
              <div className={`metric-icon ${tone}`}>{label.slice(0, 1)}</div>
              <div><span>{label}</span><strong>{value}</strong></div>
            </article>
          ))}
        </section>

        <section className="content-grid">
          <article className="panel attendance-panel">
            <div className="panel-heading"><div><p className="eyebrow">TODAY</p><h2>Attendance status</h2></div></div>
            <div className="status-bars">
              {[
                ['Clocked in', summary.clocked_in, '#1769E8'],
                ['Clocked out', summary.clocked_out, '#16A36A'],
                ['Absent', summary.absent, '#DC4545'],
              ].map(([label, value, color]) => (
                <div className="status-row" key={String(label)}>
                  <div className="status-label"><span>{label}</span><strong>{value}</strong></div>
                  <div className="bar"><i style={{ width: `${summary.total_employees ? (Number(value) / summary.total_employees) * 100 : 0}%`, background: String(color) }} /></div>
                </div>
              ))}
            </div>
          </article>

          <article className="panel">
            <div className="panel-heading"><div><p className="eyebrow">LIVE</p><h2>Operational status</h2></div></div>
            <div className="live-list">
              <div><span className="live-dot" /><div><strong>Core API</strong><small>Connected</small></div></div>
              <div><span className="live-dot" /><div><strong>Attendance sync</strong><small>Ready</small></div></div>
              <div><span className="live-dot" /><div><strong>Audit trail</strong><small>Recording</small></div></div>
            </div>
          </article>
        </section>
      </main>
    </div>
  )
}

export default App

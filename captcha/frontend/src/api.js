const DEFAULT_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000/api/captcha'

export const API_BASE = DEFAULT_BASE

export async function postJson(path, body){
  const res = await fetch(`${API_BASE}${path}`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(body)
  })
  return res.json()
}

export async function getJson(path){
  const res = await fetch(`${API_BASE}${path}`)
  return res.json()
}

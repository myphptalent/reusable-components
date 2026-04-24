import React, {useEffect, useState} from 'react'
import { postJson } from '../api'

const SITE_KEY = import.meta.env.VITE_RECAPTCHA_SITE_KEY

export default function ReCaptchaPage(){
  const [token, setToken] = useState(null)
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)

  useEffect(()=>{
    // Dynamically load reCAPTCHA script for v3 (render) if not present
    if(!SITE_KEY) return

    const src = `https://www.google.com/recaptcha/api.js?render=${SITE_KEY}`
    if(!document.querySelector(`script[src^="https://www.google.com/recaptcha/api.js"]`)){
      const s = document.createElement('script')
      s.src = src
      s.async = true
      document.body.appendChild(s)
    }
  },[])

  async function getToken(){
    setResult(null)
    if(!SITE_KEY){
      setResult({status:'error', message:'No reCAPTCHA site key configured'})
      return
    }

    setLoading(true)
    try{
      // Wait for grecaptcha to be ready and execute
      await new Promise((res)=>{
        const check = () => {
          if(window.grecaptcha && window.grecaptcha.execute){
            res(true)
          } else {
            setTimeout(check, 200)
          }
        }
        check()
      })

      const tok = await window.grecaptcha.execute(SITE_KEY, {action: 'submit'})
      setToken(tok)
    }catch(err){
      setResult({status:'error', message:String(err)})
    }
    setLoading(false)
  }

  async function verify(){
    if(!token) return
    setResult(null)
    const res = await postJson('/recaptcha/verify', { token })
    setResult(res)
  }

  return (
    <div className="card">
      <h2>Google reCAPTCHA (v3) Test</h2>
      <p>Uses your configured site key to get a token (v3). For testing you can use the demo key in <code>.env.example</code>.</p>

      <div className="input-row">
        <button className="button" onClick={getToken} disabled={loading}>{loading? 'Getting token...' : 'Get Token'}</button>
        <button className="button" onClick={verify} disabled={!token}>Verify Token</button>
      </div>

      {token && (
        <div style={{marginTop:12}}>
          <div><strong>Token:</strong></div>
          <textarea rows={4} style={{width:'100%'}} value={token} readOnly />
        </div>
      )}

      {result && (
        <div className={`result ${result.is_valid? 'success' : 'error'}`}>
          <div><strong>{result.status}</strong>: {result.message}</div>
          <div>is_valid: {String(result.is_valid)}</div>
          {result.score !== undefined && (<div>score: {String(result.score)}</div>)}
        </div>
      )}
    </div>
  )
}

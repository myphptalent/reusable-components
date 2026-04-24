import React, {useState} from 'react'
import { postJson } from '../api'

export default function ImagePage(){
  const [captcha, setCaptcha] = useState(null)
  const [answer, setAnswer] = useState('')
  const [result, setResult] = useState(null)

  async function generate(){
    setResult(null)
    const data = await postJson('/image/generate', { size: 5, width: 250, height: 100 })
    setCaptcha(data)
    setAnswer('')
  }

  async function verify(){
    setResult(null)
    if(!captcha?.captcha_id) return
    const res = await postJson('/image/verify', { captcha_id: captcha.captcha_id, answer })
    setResult(res)
  }

  return (
    <div className="card">
      <h2>Image CAPTCHA</h2>
      <p>Generate an image CAPTCHA and type the text you see.</p>
      <div>
        <button className="button" onClick={generate}>Generate Image CAPTCHA</button>
      </div>

      {captcha && (
        <div style={{marginTop:12}}>
          <div>
            <img alt="captcha" src={`data:image/png;base64,${captcha.image_base64}`} style={{border:'1px solid #ddd'}} />
          </div>
          <div className="input-row">
            <input value={answer} onChange={(e)=>setAnswer(e.target.value)} placeholder="Enter text from image" />
            <button className="button" onClick={verify}>Verify</button>
          </div>
        </div>
      )}

      {result && (
        <div className={`result ${result.is_valid? 'success' : 'error'}`}>
          <div><strong>{result.status}</strong>: {result.message}</div>
          <div>Valid: {String(result.is_valid)}</div>
        </div>
      )}
    </div>
  )
}

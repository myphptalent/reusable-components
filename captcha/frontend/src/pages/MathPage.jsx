import React, {useState} from 'react'
import { postJson } from '../api'

export default function MathPage(){
  const [difficulty, setDifficulty] = useState('easy')
  const [captcha, setCaptcha] = useState(null)
  const [answer, setAnswer] = useState('')
  const [result, setResult] = useState(null)

  async function generate(){
    setResult(null)
    const data = await postJson('/math/generate', { difficulty })
    setCaptcha(data)
  }

  async function verify(){
    setResult(null)
    if(!captcha?.captcha_id) return
    const res = await postJson('/math/verify', { captcha_id: captcha.captcha_id, answer: Number(answer) })
    setResult(res)
  }

  return (
    <div className="card">
      <h2>Math CAPTCHA</h2>
      <div>
        <label>Difficulty: </label>
        <select value={difficulty} onChange={(e)=>setDifficulty(e.target.value)}>
          <option value="easy">Easy</option>
          <option value="medium">Medium</option>
          <option value="hard">Hard</option>
        </select>
        <button className="button" style={{marginLeft:12}} onClick={generate}>Generate</button>
      </div>

      {captcha && (
        <div style={{marginTop:12}}>
          <div><strong>Question:</strong> {captcha.question}</div>
          <div className="input-row">
            <input value={answer} onChange={(e)=>setAnswer(e.target.value)} placeholder="Your answer" />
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

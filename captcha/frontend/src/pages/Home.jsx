import React from 'react'

export default function Home(){
  return (
    <div className="card">
      <h2>CAPTCHA Demo Frontend</h2>
      <p>Use the links on the left to test the three CAPTCHA types implemented on the backend:</p>
      <ul>
        <li>Math CAPTCHA: simple arithmetic questions</li>
        <li>Image CAPTCHA: render image and verify text</li>
        <li>reCAPTCHA: Google reCAPTCHA token verification</li>
      </ul>
      <p>Make sure the backend is running (default: <code>http://localhost:8000</code>).</p>
    </div>
  )
}

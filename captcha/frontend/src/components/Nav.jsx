import React from 'react'
import { Link } from 'react-router-dom'

export default function Nav(){
  return (
    <nav className="nav">
      <h1>CAPTCHA Demo</h1>
      <ul>
        <li><Link to="/">Home</Link></li>
        <li><Link to="/math">Math CAPTCHA</Link></li>
        <li><Link to="/image">Image CAPTCHA</Link></li>
        <li><Link to="/recaptcha">reCAPTCHA</Link></li>
      </ul>
    </nav>
  )
}

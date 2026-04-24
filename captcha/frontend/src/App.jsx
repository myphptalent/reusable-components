import React from 'react'
import { Routes, Route, Navigate } from 'react-router-dom'
import Nav from './components/Nav'
import Home from './pages/Home'
import MathPage from './pages/MathPage'
import ImagePage from './pages/ImagePage'
import ReCaptchaPage from './pages/ReCaptchaPage'

export default function App() {
  return (
    <div className="app">
      <Nav />
      <main>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/math" element={<MathPage />} />
          <Route path="/image" element={<ImagePage />} />
          <Route path="/recaptcha" element={<ReCaptchaPage />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </main>
    </div>
  )
}

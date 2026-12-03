import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import CorbelDashboard from '@/components/ui/corbel-sales-dashboard'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <CorbelDashboard />
  </StrictMode>,
)

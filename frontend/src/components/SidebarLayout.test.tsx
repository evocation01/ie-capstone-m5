import React from 'react'
import { render, screen } from '@testing-library/react'
import { describe, it, expect, beforeEach, vi } from 'vitest'
import SidebarLayout from '@/components/SidebarLayout'

// Mock next/navigation usePathname
const mockUsePathname = vi.fn()
vi.mock('next/navigation', () => ({
  usePathname: () => mockUsePathname(),
}))

describe('SidebarLayout', () => {
  beforeEach(() => {
    mockUsePathname.mockReturnValue('/')
  })

  it('renders all navigation links', () => {
    render(<SidebarLayout><div>Content</div></SidebarLayout>)
    expect(screen.getByRole('link', { name: 'Dashboard' })).toBeInTheDocument()
    expect(screen.getByRole('link', { name: 'Sensitivity Analysis' })).toBeInTheDocument()
    expect(screen.getByRole('link', { name: 'Benchmark Results' })).toBeInTheDocument()
    expect(screen.getByRole('link', { name: 'Model Comparison' })).toBeInTheDocument()
    expect(screen.getByRole('link', { name: 'Executive Summary' })).toBeInTheDocument()
  })

  it('renders children in main content area', () => {
    render(<SidebarLayout><div>Unique content here</div></SidebarLayout>)
    expect(screen.getByText('Unique content here')).toBeInTheDocument()
  })

  it('shows project phase indicator', () => {
    render(<SidebarLayout><div>Content</div></SidebarLayout>)
    expect(screen.getByText('Final Presentation')).toBeInTheDocument()
    expect(screen.getByText('100% Complete')).toBeInTheDocument()
  })

  it('renders logo text', () => {
    render(<SidebarLayout><div>Content</div></SidebarLayout>)
    expect(screen.getByText('IE-Capstone')).toBeInTheDocument()
    expect(screen.getByText('Supply Chain DSS')).toBeInTheDocument()
  })

  it('marks active route as active', () => {
    mockUsePathname.mockReturnValue('/sensitivity')
    render(<SidebarLayout><div>Content</div></SidebarLayout>)
    const sensitivityLink = screen.getByRole('link', { name: 'Sensitivity Analysis' })
    // Active link has the active gradient classes
    expect(sensitivityLink.className).toContain('bg-gradient-to-r')
  })
})
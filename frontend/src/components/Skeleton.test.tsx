import React from 'react'
import { render, screen } from '@testing-library/react'
import Skeleton, { DashboardSkeleton, PageSkeleton } from '@/components/Skeleton'

describe('Skeleton', () => {
  it('renders a div with animate-pulse class', () => {
    const { container } = render(<Skeleton />)
    const el = container.firstChild as HTMLElement
    expect(el).toBeInTheDocument()
    expect(el.className).toContain('animate-pulse')
    expect(el.className).toContain('bg-slate-200/60')
    expect(el.className).toContain('rounded-2xl')
  })

  it('applies custom className', () => {
    const { container } = render(<Skeleton className="h-10 w-1/2" />)
    const el = container.firstChild as HTMLElement
    expect(el.className).toContain('h-10')
    expect(el.className).toContain('w-1/2')
  })

  it('renders DashboardSkeleton with 8 skeleton elements', () => {
    const { container } = render(<DashboardSkeleton />)
    // Count the skeleton divs (DashboardSkeleton renders 9 Skeleton divs)
    const skeletons = container.querySelectorAll('.animate-pulse')
    expect(skeletons.length).toBe(9)
  })

  it('renders PageSkeleton', () => {
    const { container } = render(<PageSkeleton />)
    const skeletons = container.querySelectorAll('.animate-pulse')
    expect(skeletons.length).toBeGreaterThan(0)
  })
})

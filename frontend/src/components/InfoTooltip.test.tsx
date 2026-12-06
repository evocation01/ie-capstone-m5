import { render, screen, fireEvent } from '@testing-library/react'
import { describe, it, expect } from 'vitest'
import InfoTooltip from '@/components/InfoTooltip'

describe('InfoTooltip', () => {
  it('renders children trigger', () => {
    render(
      <InfoTooltip title="Test Label" content="This is test tooltip content">
        <span>Hover me</span>
      </InfoTooltip>
    )

    expect(screen.getByText('Hover me')).toBeInTheDocument()
  })

  it('shows tooltip content on hover', () => {
    render(
      <InfoTooltip title="Test Label" content="This is test tooltip content">
        <span>Hover me</span>
      </InfoTooltip>
    )

    fireEvent.mouseEnter(screen.getByText('Hover me'))
    expect(screen.getByText('Test Label')).toBeInTheDocument()
  })
})
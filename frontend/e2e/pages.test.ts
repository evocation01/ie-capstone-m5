import { test, expect } from '@playwright/test'

test('Dashboard page loads with all sections', async ({ page }) => {
  await page.goto('/')

  // Check page title
  await expect(page).toHaveTitle(/IE Capstone DSS/)

  // Verify navigation links exist
  await expect(page.getByRole('link', { name: 'Dashboard' })).toBeVisible()
  await expect(page.getByRole('link', { name: 'Sensitivity Analysis' })).toBeVisible()
  await expect(page.getByRole('link', { name: 'Benchmark Results' })).toBeVisible()
  await expect(page.getByRole('link', { name: 'Model Comparison' })).toBeVisible()
  await expect(page.getByRole('link', { name: 'Executive Summary' })).toBeVisible()
  // Check main heading
  await expect(page.getByRole('heading', { name: 'Decision Support System' })).toBeVisible()
})

test('Benchmark Results page loads', async ({ page }) => {
  await page.goto('/benchmark')

  // Check main heading
  await expect(page.getByRole('heading', { name: 'Benchmark Results' })).toBeVisible()

  // Check table has data
  const table = page.getByRole('table')
  await expect(table).toBeVisible()
  const rows = table.locator('tbody tr')
  await expect(rows.first()).toBeVisible()
})

test('Sensitivity Analysis page loads', async ({ page }) => {
  await page.goto('/sensitivity')

  // Check main heading
  await expect(page.getByRole('heading', { name: 'Sensitivity Analysis' })).toBeVisible()

  // Check control panel content
  await expect(page.getByText('Cost Parameters')).toBeVisible()
  await expect(page.getByText('Cost Trade-off Curve')).toBeVisible()
})

test('Model Comparison page loads', async ({ page }) => {
  await page.goto('/comparison')

  // Check main heading
  await expect(page.getByRole('heading', { name: 'Model Methodology Comparison' })).toBeVisible()

  // Check tier sections exist
  await expect(page.getByText('Tier 1: Classical')).toBeVisible()
  await expect(page.getByText('Tier 2: Machine Learning')).toBeVisible()
  await expect(page.getByText('Tier 3: Deep Learning')).toBeVisible()
})

test('About page loads', async ({ page }) => {
  await page.goto('/about')

  // Check main heading
  await expect(page.getByRole('heading', { name: 'Executive Summary' })).toBeVisible()

  // Check key content
  await expect(page.getByText(/19.5% Cost Reduction/)).toBeVisible()
  await expect(page.getByText('The Sparsity Penalty Discovery:')).toBeVisible()
})
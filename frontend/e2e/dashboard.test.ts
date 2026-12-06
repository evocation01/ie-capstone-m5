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
  await expect(page.getByRole('link', { name: 'About' })).toBeVisible()
  // Check main heading
  await expect(page.getByRole('heading', { name: 'Supply Chain Forecasting' })).toBeVisible()
})

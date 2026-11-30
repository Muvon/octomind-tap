export const config = { url: new URL('./demo-app.html', import.meta.url).href, size: '1280x720', fps: 30 };

export default async function ({ page, demo }) {
  await demo.chapter('Add an order');
  await demo.type(page.getByLabel('Customer name'), 'Anna Smith');
  await page.getByRole('button', { name: 'Add order' }).click();
  await demo.pause(500);
}

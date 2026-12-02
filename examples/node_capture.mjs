import { ApifyClient } from 'apify-client';

const token = process.env.APIFY_TOKEN;
if (!token) {
    console.error('Set APIFY_TOKEN first: export APIFY_TOKEN="apify_api_..."');
    process.exit(1);
}

const client = new ApifyClient({ token });

const run = await client.actor('parsekit/clean-screenshot-pdf-generator').call({
    urls: ['https://example.com'],
    outputFormat: 'webp+pdf',
    fullPage: true,
    devicePreset: 'mobile',
    colorScheme: 'dark',
    hideCookieBanners: true,
    scrollToTriggerLazyLoad: true,
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
    console.log({
        url: item.url,
        size: `${item.imageWidth}x${item.imageHeight}`,
        screenshotUrl: item.screenshotUrl,
        pdfUrl: item.pdfUrl,
        cookieBannersRemoved: item.cookieBannersRemoved,
    });
}

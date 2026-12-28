# Error Handling

Be transparent about what was and was not retrieved. Never imply that extraction succeeded if the tool did not return usable content.

## Invalid or unsupported URL

Accept only a well-formed `http` or `https` article URL with a host. Explain what is invalid and ask for a corrected URL. Do not attempt extraction for other schemes or malformed input.

## Extraction failure or unavailable tool

State that the Agensi Firecrawl extraction failed or is unavailable. Do not fabricate article details or present a summary as source-based. If useful, ask the user to retry or paste the article text.

## Empty extraction

Explain that no usable article text was returned. Do not substitute the page title, snippets, or assumptions for the article body.

## Incomplete, long, or truncated content

Summarize only the content actually available. For long pages, prioritize the thesis, supporting arguments, significant evidence, and conclusion. If the extraction appears partial or truncated, disclose that the summary may omit parts of the article.

## Paywall or blocked page

Do not attempt to bypass access controls. Explain that only the accessible content can be summarized, disclose if it is insufficient, and invite the user to provide text they are authorized to share.

## Unsupported webpage

If the page is not an article or the extracted material is mostly unrelated page chrome, explain that a reliable article summary cannot be produced. Ask for an article URL or supplied text.

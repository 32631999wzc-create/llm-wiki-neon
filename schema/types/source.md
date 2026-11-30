# Source

Use `type: source`. See [global fields](../schema.md), [Vocabulary](../vocabulary.yaml), and [Relations](../relations.md).

## Subtypes

- **Text and image.** Use `text_image` for static text, images, figures and their combinations. Examples include articles, reports, image posts and text-based chat exports.
- **Audio and video.** Use `audio_video` for recorded narration, interviews and demos. Preserve the original medium classification when working from transcripts, subtitles or keyframes.

Preserve the speaker, turn order and evidence locations when they affect interpretation.

## Fields

| Field | Type | Requirement |
| --- | --- | --- |
| `source_url` | String | Optional. Use the original HTTP(S) publication URL. |
| `platform` | Enum | Optional unless `external_id` is present. Use [Vocabulary](../vocabulary.yaml). |
| `external_id` | String | Optional. Quote the exact opaque identifier, including leading zeros such as `"00123"`. |
| `content_hash` | String | Optional. SHA-256 of preserved original bytes as 64 hexadecimal characters. Exclude the Source note and later annotations. |
| `published_at` | Date | Optional independently verified publication date. |
| `collected_at` | Date | Required first intake date. |
| `processed_at` | Date | Required after the first successful archive. Keep the original value in later updates. |
| `coverage` | Enum | Required. Use [Vocabulary](../vocabulary.yaml). |

`status` describes processing and `coverage` describes available substantive content. A `processed` Source needs `processed_at`, and can have `full` or `partial` coverage when its summary and key content have evidence. `metadata_only` is compatible with `pending`, `processing` or `failed`.

## Source identity

1. Establish at least one identity. Prefer the verified combination of `platform` and `external_id`, then a normalized original URL. Use `content_hash` as a local identity when publication identity and URL are unavailable.
2. Reuse the existing valid Source, archived original and UUID for a confirmed duplicate publication. Verify access to the original before discarding duplicate intake or exclusive attachments. Keep shared attachments.
3. Treat equal hashes as duplicate candidates when separate records already exist. A conflicting known platform or work ID blocks automatic merging. Keep distinct platform publications as separate Sources and document the cross-post, repost or version relation in the body. Similar titles and subjects do not establish identity.
4. Preserve original evidence and a change trail if the saved original representation changes.

## Chinese-language sources

Use `douyin` for 抖音, `xiaohongshu` for 小红书, `bilibili` for 哔哩哔哩, and `zhihu` for 知乎. Use `wechat_official_account` for 微信公众号 articles and `wechat` for other native WeChat content. For ordinary websites or local material, omit `platform` if no enum applies.

Prefer the stable URL or work ID after resolving a share link where possible. Remove only parameters known to be non-identifying, and preserve parameters that identify the work. If a clip is available only as a screenshot, OCR, restricted preview or incomplete transcript, record the available material, identifier and coverage without inferring missing text. Link OCR to its source image and timestamps to the original audio or video. Preserve original titles, author names and script.

## Originals archive

- **Paths.** Place a verified Source in `02-Sources/<subtype-dir>/YYYY-MM-DD/` and its original in `02-Sources/_Originals/YYYY-MM-DD/`. Both dates are the verified first archive date, `processed_at`. Preserve the original wording, source metadata and relevant attachments.
- **References.** Link to the actual original in **Original and Evidence Locations**. Check that the original and attachments open and that all affected links resolve. Leave ambiguous identities, dates, path conflicts or unverifiable links in intake, with the next check noted.
- **Cleanup.** Remove the intake item after the archive is verified. A confirmed duplicate uses the existing archive and needs no separate backup.

### Image attachment names

On first archive, rename opaque local filenames that belong exclusively to a text-and-image clipping to `SourceTitle-NN.ext`, based on first appearance and with at least two digits. Repeated references use the same number. Preserve meaningful names and existing numbering. Use the next number for later additions. Verify remote or ambiguous attachments separately.

Confirm ownership, order and collision-free paths before changing links. Update only affected local attachment links in preserved clips. Keep text, captions, properties and image bytes. Retain the pre-edit clip and its hashable original bytes, and record old-to-new names in the Source. Verify paths, numbering, image readability and updated references before clearing intake. If a grouped rename fails, restore that group's paths and links and record the failure.

## Required sections

| English heading | Chinese heading | Purpose |
| --- | --- | --- |
| Source Information | 来源信息 | Verified author or publisher, identity and origin |
| Summary | 内容摘要 | An evidence-based overview |
| Key Content | 关键内容 | Important claims and evidence |
| Original and Evidence Locations | 原始内容与定位 | Openable original, attachment links and specific locations |
| Content Gaps | 内容缺口 | Substantive omissions or `None` / `无` when none are known |

For text-and-image Sources, preserve article structure and locate images, captions, tables and OCR. For audio-and-video Sources, preserve available transcript, relevant visual details and time ranges. Cite by section, figure, time range or speaker turn as appropriate.

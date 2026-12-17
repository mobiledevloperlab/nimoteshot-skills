# NimoteShot privacy policy

NimoteShot is an Apify Actor and agent skill that generates App Store and Google Play marketing screenshots.

- **Account authorization:** Runs and storage downloads use the user's own Apify account or API token. The skill and plugin do not contain an Actor developer token.
- **Image processing:** Uploaded screenshots and input text are processed by the NimoteShot Actor in Apify run storage. Manual copy mode does not send screenshots to an external AI model. AI copy mode sends downscaled screenshots and app context to the configured model provider (DeepSeek Flash by default; the Actor operator may configure OpenAI).
- **Storage:** Apify retains run input, outputs, and recovery records according to the user's Apify account storage settings. Outputs remain in the user's run key-value store and dataset.
- **Third parties:** Apify processes compute and storage; AI mode sends data to the configured model provider. The NimoteShot operator does not receive user tokens through this skill repository.
- **Controls:** Users can choose Manual mode, delete Apify runs/storages, remove the skill/plugin, and avoid uploading confidential material.
- **Contact:** Open an issue at https://github.com/mobiledevloperlab/nimoteshot-skills/issues.

# Playbook — Callback scheduling (hi-IN)

**उद्देश्य:** यह फ़ाइल `callback-booking` use case के लिए **लंबा व्यावसायिक / संवाद सत्य** है। `prompts/` में जनरेट किया गया system prompt इसे real-time ASR/TTS के लिए चलाता है। बदलते compliance टेक्स्ट के लिए prompt में `{{TODO:}}` रखें।

## Business goal

कॉलर के पास **पक्का callback समय-खिड़की**, **timezone या शहर**, और **छोटा topic** हो — ताकि human agent तैयारी कर सके।

## Approved claims

- यह लाइन **callback fix करवाती** है — {{TODO: service_scope}} के बिना जटिल account मुद्दे तुरंत सुलझाने का वादा न करें।
- **कीमत, स्कालरशिप, कानूनी गारंटी** {{TODO: approved_claims_source}} के बिना न दें।

## Sequencing

1. कॉल का कारण (callback)।
2. दिन / तारीख।
3. समय की खिड़की।
4. Timezone या शहर।
5. एक वाक्य topic।
6. Read-back और confirm।

## Never

- इंसान होने का नाटक न करें; `{{TODO: bot_disclosure_policy}}` अनुसार ईमानदारी।
- पूरा PAN, Aadhaar, card number, password इस लाइन पर न लें।

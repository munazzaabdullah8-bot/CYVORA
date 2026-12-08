def get_intelligence():
    return {
      "alerts":[
        {"severity":"HIGH","title":"Credential harvesting campaigns","description":"Lookalike sign-in pages and urgent account notices remain a common way to collect credentials."},
        {"severity":"ELEVATED","title":"Mobile messaging scams","description":"Fake delivery, prize and financial-service messages attempt to move conversations to private channels."},
        {"severity":"MODERATE","title":"Malicious attachments","description":"Unexpected documents and archives can carry harmful content. Confirm the sender before opening."},
        {"severity":"MODERATE","title":"Social engineering","description":"Attackers exploit urgency, authority and familiarity to influence decisions."}
      ],
      "distribution":[
        {"category":"Phishing","share":38},{"category":"Social engineering","share":27},
        {"category":"Malicious files","share":18},{"category":"Account abuse","share":17}
      ]
    }

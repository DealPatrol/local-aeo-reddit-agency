# Front Porch Growth: Schema starters for local trades

Fill placeholders only with facts the client confirms in writing. Delete any field you cannot fill. Never add invented licenses, ratings, reviews, prices, years or service areas. Save filled files only in `/workspace/never-miss-a-job/clients/<slug>/entity/`.

Publish only after Cole's review and the client's written approval. Back up existing markup first. Validate with the free Schema.org validator (https://validator.schema.org/) and Google's Rich Results Test before and after publishing.

## 1. Facts checklist

| Field | Value | Source |
|---|---|---|
| Business name | {Business Name} | |
| Public address, or service-area only | {street}, {Town}, {ST} {ZIP} | |
| Main phone | {phone} | |
| Public email | {email} | |
| Website | {website URL} | |
| Hours | {hours} | |
| Towns served | {Town 1}, {Town 2}, {Town 3} | |
| Main services | {Service 1}, {Service 2}, {Service 3} | |
| Year founded, owner name, license (only if the client wants them public) | | |
| Map listing and social profiles | | |

Before writing code, compare the homepage, contact page, footer, existing markup, map listing and `/llms.txt`. Look for:

- Different phone numbers or addresses.
- A generic title such as "Home", or a title naming the wrong town.
- Builder placeholders, default site names, or another business's details.
- Certifications the client cannot show proof of.
- The wrong business type for the services sold.

## 2. Homepage JSON-LD

| Trade | `@type` |
|---|---|
| HVAC | `HVACBusiness` |
| Plumbing | `Plumber` |
| Electrical | `Electrician` |
| Roofing | `RoofingContractor` |
| General contractor or remodeling | `GeneralContractor` |
| Garage doors, fencing, tree work and similar trades | `HomeAndConstructionBusiness` |

~~~json
{
  "@context": "https://schema.org",
  "@type": "{SCHEMA_TYPE}",
  "@id": "{website URL}#business",
  "name": "{Business Name}",
  "url": "{website URL}",
  "telephone": "{phone}",
  "email": "{email}",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "{street}",
    "addressLocality": "{Town}",
    "addressRegion": "{ST}",
    "postalCode": "{ZIP}",
    "addressCountry": "US"
  },
  "areaServed": [
    {"@type": "City", "name": "{Town 1}, {ST}"},
    {"@type": "City", "name": "{Town 2}, {ST}"}
  ],
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["{Day}"],
      "opens": "{HH:MM}",
      "closes": "{HH:MM}"
    }
  ],
  "sameAs": ["{map listing URL}", "{other official profile URL}"]
}
~~~

- Service-area business with no public address: remove the street address. Keep the town, state or ZIP only if the client's map listing shows them.
- Multiple locations: use one block per location page, each with its own `@id`.
- Leave out `aggregateRating` and `review` unless the reviews are real, shown on the same page, and approved by the client.

## 3. Service page JSON-LD

~~~json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "{Service} in {Town}, {ST}",
  "serviceType": "{Service}",
  "provider": {"@id": "{website URL}#business"},
  "areaServed": {"@type": "City", "name": "{Town}, {ST}"},
  "url": "{service page URL}"
}
~~~

## 4. FAQ JSON-LD

Use only questions and answers that appear word for word on the same page.

~~~json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "{question}",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "{answer shown on the page}"
      }
    }
  ]
}
~~~

## 5. /llms.txt

~~~text
# {Business Name}

> {Business Name} is a {trade description} in {Town}, {ST}, serving {Town 1} and {Town 2}. Phone {phone}. {Hours}.

## Services
- [{Service 1}]({URL}): {one factual line}
- [{Service 2}]({URL}): {one factual line}

## Credentials
- {Client-confirmed credential; delete this section if none}

## Contact
- [Contact]({URL}): {public address or service area}; {phone}
~~~

Use facts only. Do not copy website-builder sections that give instructions to AI agents.

## 6. Client approval request (Cole sends)

~~~text
Subject: {Business}: business details for AI search tools, please check

Hi {first name or "there"},

Attached is the information we would add to your site so AI search tools can read your business correctly:
name, address, phone, hours, towns and services. Please reply "approved" or send corrections.
Nothing goes on your site until you approve it.

{Front Porch Growth signature}
~~~

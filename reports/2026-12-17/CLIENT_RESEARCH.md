# Client Requirement & Premium Website Research

**Prepared on:** December 17, 2026
**Project:** Harivya Digital Solutions — Demo Website System
**Purpose:** Research premium brand websites, document client requirements, and create a reverse-engineering blueprint for the demo websites.

---

## 1. Services We Provide

Harivya Digital Solutions focuses on:

- Premium website design and development
- High-converting landing pages
- Business automation with n8n
- AI integrations for daily operations
- SEO and performance optimisation
- Ongoing support and maintenance

The demo websites must reflect these services through premium visuals, fast performance, clear conversion paths, and practical business functionality.

---

## 2. Client Requirement Research

Across local businesses, clinics, restaurants, gyms, schools, and real-estate brands, the same core requirements appear repeatedly.

### Trust and Credibility

- Clear business name, location, and contact details
- Real photos, testimonials, and reviews
- Service or product clarity
- Transparent pricing or enquiry options
- Professional brand consistency

### Conversion Paths

- Call button
- WhatsApp button
- Enquiry form
- Appointment or booking form
- Directions / Google Maps
- Menu, catalogue, or service list

### Mobile-First Experience

Most local customers arrive from mobile search, Instagram, or WhatsApp. The mobile experience must be clean, fast, and thumb-friendly.

### Local SEO

- Proper page titles and meta descriptions
- Local business schema
- Location-specific content
- Fast loading speed
- Google Business Profile integration

### Content Structure

- Strong hero message
- Social proof near the top
- Services or menu
- Gallery or portfolio
- Process or about section
- Testimonials
- FAQ
- Final call to action

---

## 3. Top 10 Premium Reference Websites

These references are for studying layout, motion, typography, and conversion patterns. Do not copy code, text, or assets. Recreate the principles with original design.

| # | Website | Category | What to Learn |
|---|---|---|---|
| 1 | Locomotive | Creative agency | Fluid navigation and impactful scroll animations |
| 2 | Immersive Garden | Digital agency | Immersive visuals and premium interaction design |
| 3 | OFF+BRAND — Lando Norris | Sports / personal brand | Strong art direction and cinematic pacing |
| 4 | Knapsack Creative | Creative agency | Warm editorial aesthetic and storytelling typography |
| 5 | Higglo Digital | Digital agency | Clean agency layout and confident hierarchy |
| 6 | One Medical | Healthcare | Premium consumer-brand feel with warm, lifestyle-forward design |
| 7 | Maven Clinic | Healthcare | Soothing green palette, trust, and calm visual rhythm |
| 8 | Function Health | Health tech | Data-led storytelling and modern product presentation |
| 9 | Tend Health | Healthcare | Friendly, approachable healthcare experience |
| 10 | Cleveland Clinic | Hospital / healthcare | Clear calls to action and organised service navigation |

### Additional References

- Mayo Clinic: simple search and large-information architecture
- Studio Loop: modern studio presentation
- Pear: premium minimal agency styling

---

## 4. Premium Design Patterns to Reverse Engineer

### Visual System

- Large, confident typography
- Strong hero headline with one clear supporting line
- Generous whitespace
- Limited colour palette with one accent colour
- Consistent border radius and shadow system
- High-quality imagery with controlled cropping
- Subtle grain, gradients, or glass effects used sparingly

### Layout System

- 12-column desktop grid
- Single-column mobile flow
- Max content width around 1100–1200px
- Sticky navigation with clear CTA
- Alternating section rhythm
- Cards only when they improve scanning

### Motion System

- Subtle fade and rise on scroll
- Hover lift on cards and buttons
- Smooth dropdown transitions
- Page-load reveal for hero content
- Respect `prefers-reduced-motion`
- Avoid animation that blocks reading or conversion

### Conversion System

- Primary CTA repeated at logical points
- WhatsApp and call buttons on mobile
- Short enquiry form with minimal fields
- Trust badges, reviews, and client logos
- Clear next step after every section

### Content System

- Benefit-led headlines
- Specific service descriptions
- Real outcomes instead of generic claims
- Short paragraphs
- Scannable lists
- FAQ section for common objections

---

## 5. Reverse-Engineering Blueprint for the Repository

Use a shared foundation so every demo website can be built quickly without losing quality.

```text
demos/
  _shared/
    tokens.css
    base.css
    components.css
    motion.js
  clinic/
    index.html
  gym/
    index.html
  restaurant/
    index.html
  kirana/
    index.html
  chicken-shop/
    index.html
  cloth-store/
    index.html
  supermarket/
    index.html
  travel/
    index.html
  insurance/
    index.html
  real-estate/
    index.html
  school/
    index.html
```

### Shared Design Tokens

- Colour palette
- Type scale
- Spacing scale
- Radius scale
- Shadow scale
- Button variants
- Container widths

### Shared Components

- Header with dropdown navigation
- Mobile menu
- Hero section
- Service cards
- Menu or product grid
- Gallery
- Testimonials
- FAQ accordion
- Contact form
- WhatsApp float
- Footer

### Shared JavaScript

- Mobile menu toggle
- Dropdown accessibility
- Scroll reveal
- FAQ accordion
- Form validation
- Sticky header behaviour

---

## 6. Demo Website Build Order

### Batch 1 — Local Business

- Gym
- Kirana Shop
- Chicken Shop
- Hotel / Tiffin / Restaurant

### Batch 2 — Retail and Travel

- Cloth Store
- Supermarket E-commerce
- Travel Website

### Batch 3 — Professional Services

- Insurance
- Real Estate
- School

Clinic is already live and serves as the first reference implementation.

---

## 7. Quality Checklist for Every Demo

- Mobile, tablet, and desktop tested
- Lighthouse performance above 90 where possible
- Accessible colour contrast
- Keyboard-accessible navigation
- Working WhatsApp and call links
- Working enquiry form
- SEO title and meta description
- Local business schema
- Optimised images
- No broken links
- Clear demo badge
- Portfolio dropdown entry added
- Live URL added to `demo-projects.html`

---

## 8. Next Steps

1. Approve the shared design system.
2. Build the Gym demo as the first Batch 1 website.
3. Reuse the shared components for Kirana, Chicken Shop, and Restaurant.
4. Publish each demo and add it to the portfolio dropdown.
5. Continue with Batch 2 and Batch 3.

---

## 9. Source References

- Top agency websites 2026: https://www.elias.studio/en/blog/post/top-30-des-meilleurs-sites-internet-dagences
- Awwwards Annual Awards: https://awwwards.com/annual-awards/winners
- Healthcare website examples: https://webflow.com/blog/web-design-for-healthcare
- Best healthcare website designs: https://colorlib.com/wp/healthcare-website-designs/
- Hospital website design examples: https://kanopi.com/blog/hospital-web-design/
- Digital agency website examples: https://colorlib.com/wp/digital-agency-website-examples/

---

**End of Research Document**

# UML Educational Website Design Guidelines

## Design Approach
**Selected Approach:** Custom educational design with pastel aesthetic  
**Justification:** Educational content requires clarity and approachability. The pastel theme creates a friendly, non-intimidating learning environment while maintaining professionalism.

## Color Palette (User-Specified)
- **Primary Pastels:** Baby blue, peach, lavender, mint
- **Usage:** Rotate these colors across cards, sections, and accents to create visual variety while maintaining cohesion
- **Backgrounds:** Very light tints of pastels for sections, pure white for main content areas
- **Shadows:** Soft, subtle shadows using low opacity pastels for depth

## Typography
- **Headings:** Modern sans-serif (Inter, Poppins, or Outfit via Google Fonts)
  - H1: 2.5rem (3rem desktop) - bold weight
  - H2: 2rem (2.5rem desktop) - semibold
  - H3: 1.5rem - medium weight
- **Body:** Same sans-serif family, regular weight, 1rem base with 1.6 line-height
- **Notation Lists:** Monospace font (Fira Code or JetBrains Mono) for technical UML terms

## Layout System
**Spacing Units:** Tailwind-style units of 4, 8, 12, 16, 24, 32
- Section padding: 32-48 (py-8 to py-12)
- Card padding: 16-24 (p-4 to p-6)
- Element margins: 8, 16, 24 for consistency

**Container Strategy:**
- Max-width: 1200px for content
- Home page cards: 2x2 grid on desktop, single column on mobile
- Diagram pages: Single column, full-width sections with inner containers

## Component Library

### Navigation Bar
- Fixed top position with subtle backdrop blur
- Horizontal layout with logo/title left, navigation links right
- Links: Home, Use Case, Activity, Class, Sequence
- Smooth underline animation on hover (slide-in effect)
- Mobile: Hamburger menu with slide-out panel
- Height: 64px, consistent across all pages

### Home Page Cards (4 Diagram Links)
- Grid: 2 columns on desktop (grid-cols-2), 1 on mobile
- Rounded corners: border-radius 16px
- Each card features:
  - Icon or illustration representing the diagram type
  - Diagram name as heading
  - Short one-line description
  - Hover effect: lift (translateY -4px) + enhanced shadow
  - Transition duration: 300ms ease
- Spacing: gap-6 between cards

### Diagram Page Sections (3 per page)
**Section 1 - Name + Basic Info:**
- Large heading with diagram name
- 2-3 paragraph introduction with clear typography hierarchy
- Background: lightest pastel tint

**Section 2 - Notations:**
- Grid layout for notation items (2-3 columns on desktop)
- Each notation card:
  - Rounded container with pastel background
  - Notation symbol/name in monospace
  - Short description below
  - Subtle hover effect (scale 1.02)

**Section 3 - Example Diagram:**
- Centered container with max-width
- Placeholder box with dashed border for diagram
- Caption below explaining the example
- Background: contrasting pastel from other sections

### Visual Elements
- **Rounded Corners:** All cards, buttons, and containers use 12-16px border-radius
- **Shadows:** Multiple layers - base shadow (rgba with pastel tint), hover shadow (stronger, larger spread)
- **Borders:** Avoid harsh borders; use subtle 1px borders with pastel tints or rely on shadows

## Animations & Interactions

**Page Load:**
- Fade-in animation for all content (opacity 0 to 1, 600ms)
- Stagger effect: cards appear sequentially with 100ms delay

**Hover Effects:**
- Cards: Lift 4px + enhanced shadow + slight scale (1.02)
- Navigation links: Underline slide-in from left
- Buttons: Background color shift (lighter pastel) + scale 1.05
- Transition timing: 300ms cubic-bezier ease

**Scroll Animations:**
- Sections fade in as they enter viewport (Intersection Observer)
- Smooth scroll behavior for navigation links

**Background Animation (Home Page):**
- Subtle gradient animation or floating geometric shapes
- Slow movement (20-30s duration) for calm effect
- Use CSS keyframes with pastel color shifts

## Responsive Breakpoints
- **Mobile:** < 768px - Single column, stacked navigation
- **Tablet:** 768px - 1024px - 2-column grids where appropriate
- **Desktop:** > 1024px - Full multi-column layouts

## Images
**Home Page:**
- No large hero image; use animated gradient background with floating geometric elements
- Optional small icons for each diagram card

**Diagram Pages:**
- No hero images
- Example section: Placeholder boxes indicating where ASCII diagrams or diagram images would appear
- Decorative elements: Small pastel icons representing UML concepts

## Accessibility
- Minimum contrast ratio 4.5:1 for text (use darker pastel tints for text on light backgrounds)
- Focus states: Visible outline with pastel accent color
- Keyboard navigation: Clear focus indicators on all interactive elements
- Semantic HTML throughout

## Quality Standards
- All interactive elements have visible hover states
- Consistent spacing rhythm throughout
- No content cramming - generous whitespace
- Mobile-first responsive design
- Smooth transitions feel natural, not jarring
- Loading states for any dynamic content
- Clean, organized code structure matching the specified folder layout
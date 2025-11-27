# UML Educational Website

## Overview

This is a UML (Unified Modeling Language) educational website built with Flask. The application serves as an interactive learning resource for understanding different types of UML diagrams, including Use Case, Activity, Class, and Sequence diagrams. The site presents educational content with a friendly, pastel-themed interface designed to make technical learning approachable and engaging.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture

**Template Engine**: Jinja2 (Flask's default templating engine)
- **Rationale**: Provides server-side rendering with minimal JavaScript requirements, keeping the application lightweight and SEO-friendly
- **Structure**: Separate HTML templates for each diagram type (index, usecase, activity, classdiagram, sequence)
- **Shared Components**: Consistent navigation bar across all pages using template inheritance patterns

**CSS Architecture**: Custom CSS with CSS variables
- **Design System**: Pastel color palette defined as CSS custom properties (baby blue, peach, lavender, mint) for consistent theming
- **Typography**: Google Fonts integration (Poppins for UI, Fira Code for technical notation)
- **Layout**: Responsive grid system for home page cards (2-column desktop, single-column mobile)
- **Spacing**: Tailwind-inspired spacing units (4, 8, 12, 16, 24, 32) for consistency

**JavaScript Interactions**: Vanilla JavaScript for progressive enhancement
- **Mobile Navigation**: Hamburger menu toggle for responsive navigation
- **Scroll Animations**: Intersection Observer API for fade-in effects on sections
- **Smooth Scrolling**: Native smooth scroll behavior for anchor links
- **Progressive Enhancement**: All functionality works without JavaScript, JS only adds polish

### Backend Architecture

**Web Framework**: Flask (Python micro-framework)
- **Rationale**: Lightweight framework suitable for content-focused websites without complex backend logic
- **Routing Strategy**: Simple route-per-page approach with dedicated endpoints for each diagram type
- **No Database**: Static content delivery model - no persistence layer needed for this educational content
- **Session Management**: Session secret configured via environment variable for future extensibility

**Application Structure**:
- `app.py`: Main application with route definitions
- `main.py`: Entry point that imports the Flask app
- **Pros**: Simple, maintainable structure for content-driven sites
- **Cons**: Adding dynamic features (user accounts, progress tracking) would require architectural changes

**Deployment Configuration**:
- Host: 0.0.0.0 (accessible from any network interface)
- Port: 5000
- Debug mode enabled for development

### Content Delivery Strategy

**Static Content Approach**:
- Educational content embedded directly in HTML templates
- No content management system or dynamic content generation
- **Rationale**: Content is stable and doesn't require frequent updates; keeps infrastructure simple
- **Alternative Considered**: Markdown-based content with dynamic rendering, but rejected to minimize complexity

**Asset Organization**:
- `/static/style.css`: Global styles and design system
- `/static/script.js`: Client-side interactions
- `/templates/`: HTML templates for each page

## External Dependencies

### Third-Party Services

**Google Fonts API**:
- Fonts loaded: Poppins (weights 300-700), Fira Code (weights 400-500)
- Purpose: Typography for modern, readable educational interface
- Integration: CSS `@import` statement in stylesheet

### Python Dependencies

**Flask Framework**:
- Core web framework for routing and template rendering
- Version: Not pinned in visible configuration (should be specified in requirements.txt)

**Environment Variables**:
- `SESSION_SECRET`: Used for Flask session encryption
- Purpose: Enables future session-based features (user preferences, progress tracking)

### Browser APIs

**Intersection Observer API**: For scroll-triggered animations
**Smooth Scroll API**: For enhanced navigation experience

### Development Dependencies

No build tools, transpilers, or bundlers required - pure HTML/CSS/JS approach for simplicity.
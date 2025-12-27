# Architecture

Spirit is intentionally split into two packages: a Python backend that talks to image providers, and a TypeScript SDK that consumes the backend's HTTP API. Most of the interesting logic lives in the backend; the SDK is a thin client layer.

## Why separate packages

Image generation involves long-lived requests, secrets, and rate limits. None of that belongs in browser code. The backend handles all of it, and the SDK handles only what's left: making HTTP calls and rendering the result.

## Backend pipeline

A request hits `POST /generate` with a prompt and a `GenerationConfig`. The flow:

1. **Prompt expansion** (`spirit.prompts.expander`)
   Builds a structured prompt by combining the user input with garment context, placement geometry, palette constraints, and a tuned negative prompt that suppresses photorealism, watermarks, and other things that don't print.

2. **Dimension calculation** (`GenerationConfig.render_dimensions`)
   Converts the configured inches to pixels at 300 DPI by default. A 12 by 14 t-shirt graphic ends up at 3600 by 4200.

3. **Provider call** (`spirit.generators.providers`)
   Sends the expanded prompt to whichever ImageProvider is configured. Defaults to Replicate with FLUX. Each provider implements the same interface, so swapping providers is one line.

4. **Design assembly** (`spirit.generators.merch.MerchGenerator`)
   Wraps the raw bytes plus metadata into a Design object the API can return.

## Why garment context matters

Most image generators don't know they're producing apparel. Without garment context, the model produces full pictures with backgrounds, gradients, and tiny details that screen printers can't reproduce. The expander forces every prompt through a garment frame:

- "screen-printed t-shirt graphic" → tells the model to produce flat, bold, vector-feeling output
- "transparent background" → kills the white box around the design
- "no fine gradients, no photorealism" → the negative prompt suppresses things that look fine on screen but turn into mud on a hoodie

This is a small set of words but it changes outputs dramatically.

## Brand kits

A brand kit is a JSON file with a palette, style keywords, and forbidden keywords. When a kit id is passed in a config, the expander pulls the kit's palette into the prompt as a hard constraint and adds the style keywords as soft modifiers. Forbidden keywords go into the negative prompt.

The current store is file-based. A real deployment would back it by a database, but for the design phase the file store is enough.

## SDK

The SDK is a small package: one client class (`SpiritClient`), one hook (`useGenerate`), one component (`DesignPreview`), and a mockup geometry helper. Everything else is types.

The hook is opinionated: it keeps loading, error, and design state in one place, and exposes a `generate` function and a `reset` function. We chose this over a more flexible "fetcher pattern" because the most common UI flow is one button, one preview, and we wanted that case to be one line.

## What we didn't ship

- **Real-time generation streaming**: Replicate doesn't support it for FLUX yet, and faking it server-side wasn't worth the complexity.
- **Mockup compositing in the browser**: The `buildMockupOverlay` helper returns geometry only. Actual compositing (drawing the design onto a garment image) is left to the consumer's canvas or to the print provider.
- **Server-side caching of designs**: Designs are returned as base64 in the response and the consumer is expected to store them. We may add a designs index in a later release.




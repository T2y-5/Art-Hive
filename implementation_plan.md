# Implementation Plan - Admin Privileges and Art Assets

The goal is to replace placeholder images with AI-generated art and verify that administrative privileges (category management, user banning, post deletion) are functioning as expected.

## Proposed Changes

### [Seed Data & Images]

#### [MODIFY] [seed.py](file:///C:/Users/My%20Pc/Desktop/ART-HIVE/seed.py)
- Update [seed()](file:///C:/Users/My%20Pc/Desktop/ART-HIVE/seed.py#6-105) to create at least one admin user.
- Replace Unsplash/placeholder URLs with paths to generated art assets.

#### [NEW] Generated Assets
- Use `generate_image` to create themed artworks:
    - `cyberpunk_hive.png`: A futuristic neon city with hive motifs.
    - `fantasy_portrait.png`: A high-fantasy character portrait.
    - `anime_sketch.png`: A stylized anime-style drawing.
    - `pixel_landscape.png`: A 16-bit style landscape.
- Save these to `app/static/img/seed/`.

### [Verification]

#### [MODIFY] [app/routes/auth.py](file:///C:/Users/My%20Pc/Desktop/ART-HIVE/app/routes/auth.py)
- Ensure the login/registration logic correctly handles the `is_admin` and `is_banned` states (e.g., preventing banned users from logging in).

## Verification Plan

### Automated Tests
- None planned as the focus is on visual assets and manual privilege testing.

### Manual Verification
1. **Admin Test**: 
    - Log in with the new admin account.
    - Navigate to `/admin/categories`.
    - Add a new category "Surrealism".
    - Delete an existing category.
    - Navigate to an artist's profile and verify the "Ban" button works.
    - Verify deleting another user's post as an admin.
2. **User Test**:
    - Log in as a regular user.
    - Verify that "Admin" menu items are hidden.
    - Verify that attempting to access `/admin/categories` redirects with a flash message.
    - Verify that the user can delete their own post but not others'.
3. **Visual Audit**:
    - Check the feed to ensure generated art is displayed correctly.

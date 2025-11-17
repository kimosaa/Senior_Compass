# Senior Compass App - Product Requirements Document (PRD)

## Table of Contents
1. [Overview](#overview)
2. [Home Screen UI](#home-screen-ui)
3. [User Flows](#user-flows)
4. [Backend Architecture](#backend-architecture)
5. [Card Game Module](#card-game-module)

---

## Overview

Senior Compass is a comprehensive mobile and web application designed specifically for senior users (ages 65+). The app prioritizes **Visual Simplicity**, **High Contrast**, and **Large Tappable Areas** to accommodate common age-related challenges including:

- Reduced visual acuity
- Mild arthritis (requiring larger touch targets)
- Cognitive load reduction (simple, single-purpose screens)
- Memory support (visual cues and reminders)

### Target Users
- **Primary**: Seniors aged 65+ (e.g., Evelyn, 78)
- **Secondary**: Family members and caregivers

---

## 1. 🏡 Home Screen UI Wireframe (Simplified)

The Home Screen adheres to principles of Visual Simplicity, High Contrast, and Large Tappable Areas. The default color scheme uses high-contrast dark text on a light background.

| Component | Description | Accessibility Notes |
|-----------|-------------|---------------------|
| **Header** | Large, legible time/date. No complex menu bar. | Min 32pt font. |
| **1. Emergency Button** | Large Red Circle at the top right. Label: "HELP - 2 Second Hold". | Always visible. Haptic feedback on tap/hold. |
| **2. One-Touch Call** | Largest Button (Photo & Name). Default pre-set to "David". | Min 180x180 px. Photo-based for recognition. |
| **3. Health Manager** | Large Square Button. Icon: Pill/Clock. Label: "Medicines & Appointments". | Min 24pt font. Color: High-Contrast Green. |
| **4. Utilities** | Large Square Button. Icon: Magnifying Glass. Label: "Magnifier & News". | Min 24pt font. Color: High-Contrast Blue. |
| **5. Photo Stream Preview** | Smallest area, showing the single latest photo. Tapping navigates to the Album. | Simple "New Photo" badge if unviewed. |

---

## 2. 💊 User Flow: Adding a Medication

This flow is designed to be sequential and utilize large, single-choice buttons to accommodate mild arthritis and cognitive load challenges.

| Step | User Action | System Response & UI | Accessibility Notes |
|------|-------------|---------------------|---------------------|
| **1. Initiate** | Taps "Medicines & Appointments" on Home Screen. | Navigates to Health Manager Menu. | Confirmation chime (audio feedback). |
| **2. Select Task** | Taps large button: "Add New Medication". | Navigates to "Medication Name" input screen. | Full-screen, single-purpose view. |
| **3. Name** | Taps large input field and uses the simplified, high-contrast keyboard (or voice input). Enters "Amlodipine". Taps "Next". | Input Confirmation: Audio feedback ("Amlodipine entered"). Saves name. Navigates to dosage. | Clear, simple, sans-serif font (min 24pt). |
| **4. Dosage** | Taps one of the large pre-set buttons: "5mg", "10mg", or taps "Other" for manual input. Selects "5mg". Taps "Next". | Saves dosage. Navigates to schedule. | Large Tappable Buttons to avoid typing errors. |
| **5. Time** | Taps the large clock widget to set the time (e.g., 9:00 AM). Taps "Confirm". | Displays time as large text ("Every Day at 9:00 AM"). | Simplified Time Picker (large, high-contrast numbers). |
| **6. Review & Save** | Review Screen: Displays name, dosage, and time. Taps large button: "Save Reminder". | Confirmation Message: Full-screen pop-up: "Amlodipine Reminder Saved! ✓ Checkmark Icon." Haptic pulse and affirmative sound. | Clear language and explicit success feedback. |

---

## 3. ☁️ Backend and Data Synchronization Architecture

The architecture prioritizes security, data consistency, and minimal latency for critical features (Emergency, Communication, Reminders).

### Core Components

#### 1. Mobile Client (Swift/Kotlin)
- Manages local caching and encryption
- Communicates exclusively with the API Gateway

#### 2. API Gateway
- Acts as the single entry point
- Handles authentication (OAuth 2.0/Token-based)
- Rate limiting and request routing

#### 3. Microservices Layer

**Communication Service**
- Manages contact lists
- Video call setup (using a WebRTC signaling server proxy)
- Family sharing permissions

**Health Service**
- Stores and manages medication schedules
- Appointment data management
- Push notification scheduling

**Location/Safety Service**
- Receives and encrypts GPS pings
- Manages emergency contact list
- Alert protocol management

**Photo/File Service**
- Stores encrypted photos (S3/Blob Storage)
- Metadata management

#### 4. Database Layer

**PostgreSQL (Relational)**
- User accounts
- Metadata
- Core configuration (e.g., contact settings, roles)

**DynamoDB/Cassandra (NoSQL)**
- High-volume, time-series data
- GPS pings
- Audit logs

#### 5. Notification Service
- Integrates with Apple Push Notification Service (APNS)
- Firebase Cloud Messaging (FCM)
- Sends reliable, persistent reminders (Medications)
- Emergency alerts

#### 6. Family Web Portal
- Separate web application accessing the same API Gateway
- Restricted to viewing opt-in data (Location, Photo Stream, Health Schedule)
- Unable to modify the senior's core settings

### Data Synchronization and Encryption

**Encryption**
- All sensitive data (Health, Location) is encrypted at rest (Database/Storage)
- Encrypted in transit (TLS/SSL between Client and Gateway)

**Sync Mechanism**
- Health and Photo services use "pull-on-demand" and "push-on-change" model
- When senior changes medication time:
  - Health Service immediately pushes notification/update to family portal
  - Syncs the schedule
- Photo Album automatically syncs the latest photo metadata upon:
  - App launch
  - Pull-to-refresh

---

## 4. 🎮 Card Game Module Implementation

The Card Game Module is designed to provide cognitive stimulation and entertainment for senior users through simple, accessible card games.

### Design Principles
- **Large, Readable Output**: Uses full suit names (e.g., "Hearts" instead of "♥")
- **Simple Interface**: Clear, numbered lists for card display
- **Modular Design**: Extensible architecture for multiple card game types

### Architecture

```
cardgame/
├── __init__.py       # Package initialization
├── card.py           # Card class
├── deck.py           # Deck class with shuffling and dealing
├── player.py         # Player class with hand management
└── game.py           # Game orchestration class
```

### Class Descriptions

#### Card Class (`card.py`)
Represents a single playing card with a suit and rank.

**Attributes:**
- `suit`: String - The card's suit (Hearts, Diamonds, Clubs, Spades)
- `rank`: String - The card's rank (Ace, 2-10, Jack, Queen, King)

**Methods:**
- `__str__()`: Returns human-readable format: "Ace of Spades"
- `__eq__()`: Compares two cards for equality

**Example:**
```python
card = Card("Hearts", "Ace")
print(card)  # Output: "Ace of Hearts"
```

#### Deck Class (`deck.py`)
Represents a standard 52-card deck.

**Attributes:**
- `cards`: List of Card objects (52 cards when full)

**Methods:**
- `shuffle()`: Randomizes card order with audio feedback
- `deal()`: Removes and returns top card (or None if empty)
- `cards_remaining()`: Returns count of remaining cards

**Example:**
```python
deck = Deck()
deck.shuffle()
card = deck.deal()
```

#### Player Class (`player.py`)
Represents a player with a hand of cards.

**Attributes:**
- `name`: String - Player's name
- `hand`: List of Card objects

**Methods:**
- `draw(deck)`: Adds a card from deck to hand
- `show_hand()`: Displays all cards in readable format
- `play_card(index)`: Removes and returns card at index
- `has_cards()`: Returns True if player has cards

**Example:**
```python
player = Player("Evelyn")
player.draw(deck)
player.show_hand()
```

#### Game Class (`game.py`)
Orchestrates card game setup and gameplay.

**Attributes:**
- `deck`: Deck object
- `player`: Player object

**Methods:**
- `setup_game()`: Shuffles deck and deals initial 7 cards
- `get_deck_status()`: Returns string describing deck state
- `get_player_status()`: Returns string describing player state
- `reset_game()`: Resets to initial state

**Example:**
```python
game = Game(player_name="Evelyn")
game.player.show_hand()
game.start_loop_placeholder()
```

### Sample Output

```
[Senior Compass Card Game Setup]
Deck has been shuffled.
Dealing 7 cards to Evelyn...

--- Evelyn's Hand ---
1. 9 of Diamonds
2. 9 of Hearts
3. 2 of Diamonds
4. 7 of Hearts
5. Queen of Clubs
6. 5 of Hearts
7. 10 of Hearts
--------------------
```

### Usage Example

```python
from cardgame import Game

# Create and initialize game
game = Game(player_name="Evelyn")

# Display player's hand
game.player.show_hand()

# Player draws a card
game.player.draw(game.deck)
print("Evelyn draws a card.")
game.player.show_hand()

# Check game status
print(game.get_deck_status())
print(game.get_player_status())
```

### Future Enhancements

1. **Multiple Game Types**
   - Solitaire (Klondike)
   - Memory Match
   - Simple Poker variants

2. **Accessibility Features**
   - Voice commands for card selection
   - Audio card announcements
   - High-contrast visual themes
   - Touch gesture support

3. **Progress Tracking**
   - Game statistics
   - Achievement system
   - Difficulty adjustment

4. **Social Features**
   - Play with family members remotely
   - Share scores
   - Daily challenges

---

## Technical Requirements

### Mobile App
- **Platform**: iOS 14+ and Android 10+
- **Languages**: Swift (iOS), Kotlin (Android)
- **Frameworks**: UIKit/SwiftUI, Jetpack Compose

### Web Portal
- **Frontend**: React.js or Vue.js
- **Styling**: Tailwind CSS or Material-UI
- **State Management**: Redux or Vuex

### Backend
- **API**: Node.js/Express or Python/FastAPI
- **Database**: PostgreSQL + DynamoDB/Cassandra
- **Storage**: AWS S3 or Azure Blob Storage
- **Authentication**: OAuth 2.0, JWT tokens
- **Notifications**: APNS, FCM

### Security
- End-to-end encryption for sensitive data
- HIPAA compliance for health information
- Regular security audits
- Two-factor authentication option

---

## Development Roadmap

### Phase 1: Core Features (Months 1-3)
- Home screen with emergency button
- Contact management
- Medication reminders
- Basic health tracking

### Phase 2: Enhanced Features (Months 4-6)
- Appointment scheduling
- Photo album with family sharing
- Location services
- Card game module (basic)

### Phase 3: Advanced Features (Months 7-9)
- Family web portal
- Video calling integration
- Advanced health analytics
- Extended card game options

### Phase 4: Optimization (Months 10-12)
- Performance optimization
- Accessibility improvements
- User feedback integration
- Beta testing with senior users

---

## Success Metrics

1. **User Engagement**
   - Daily active users
   - Feature usage rates
   - Session duration

2. **Health Outcomes**
   - Medication adherence rate
   - Appointment attendance rate
   - Emergency response time

3. **Usability**
   - Task completion rate
   - Error rate
   - User satisfaction scores

4. **Technical Performance**
   - App load time < 2 seconds
   - 99.9% uptime
   - < 1 second notification delivery

---

## Conclusion

Senior Compass represents a comprehensive, accessible solution for senior citizens to manage their health, stay connected with family, and maintain cognitive engagement through games and activities. The thoughtful design prioritizes simplicity, readability, and ease of use while incorporating robust backend infrastructure for security and reliability.

The card game module serves as the foundation for cognitive engagement features, with a clear architecture that can be extended to support various game types while maintaining the accessibility standards critical for senior users.

---

**Document Version**: 1.0
**Last Updated**: November 10, 2025
**Status**: Implementation Ready

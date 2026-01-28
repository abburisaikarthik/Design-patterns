'''
Docstring for behavioural-designPatterns.templateMethod
The Template Method Pattern is a behavioral design pattern that defines the skeleton of an algorithm in a method, 
deferring some steps to subclasses.
This allows subclasses to redefine certain steps of the algorithm without changing its structure.

it defines the basic structure of the process (steps), while allowing the specific ingredients (or steps) 
to be varied depending on the cake type.
'''

# Bad/Non-Pattern Implementation
# EmailNotification handles sending emails
class EmailNotification:

    def send(self, to, message):
        print(f"Checking rate limits for: {to}")
        print(f"Validating email recipient: {to}")
        formatted = message.strip()  # String trimming
        print(f"Logging before send: {formatted} to {to}")

        # Compose Email
        composedMessage = f"<html><body><p>{formatted}</p></body></html>"

        # Send Email
        print(f"Sending EMAIL to {to} with content:\n{composedMessage}")

        # Analytics
        print(f"Analytics updated for: {to}")


# SMSNotification handles sending SMS messages
class SMSNotification:

    def send(self, to, message):
        print(f"Checking rate limits for: {to}")
        print(f"Validating phone number: {to}")
        formatted = message.strip()  # String trimming
        print(f"Logging before send: {formatted} to {to}")

        # Compose SMS
        composedMessage = f"[SMS] {formatted}"

        # Send SMS
        print(f"Sending SMS to {to} with message: {composedMessage}")

        # Analytics (custom)
        print(f"Custom SMS analytics for: {to}")


# Main function to test sending notifications
if __name__ == "__main__":
    # Create objects for both notification services
    emailNotification = EmailNotification()
    smsNotification = SMSNotification()

    # Sending email notification
    emailNotification.send("example@example.com", "Your order has been placed!")

    print(" ")

    # Sending SMS notification
    smsNotification.send("1234567890", "Your OTP is 1234.")


'''
in the above non-pattern implementation, both EmailNotification and SMSNotification 
classes have duplicated code for common steps like rate limiting, validation, formatting, logging, and analytics.

with the Template Method Pattern, we can extract these common steps into a base class, 
and let the subclasses implement only the specific steps for composing and sending the notifications.
This reduces code duplication and improves maintainability.
'''

# Abstract class defining the template method and common steps
class NotificationSender:

    # Template method
    def send(self, to, rawMessage):
        # Common Logic
        self.rateLimitCheck(to)
        self.validateRecipient(to)
        formatted = self.formatMessage(rawMessage)
        self.preSendAuditLog(to, formatted)
        
        # Specific Logic: defined by subclasses
        composedMessage = self.composeMessage(formatted)
        self.sendMessage(to, composedMessage)
        
        # Optional Hook
        self.postSendAnalytics(to)

    # Common step 1: Check rate limits
    def rateLimitCheck(self, to):
        print(f"Checking rate limits for: {to}")

    # Common step 2: Validate recipient
    def validateRecipient(self, to):
        print(f"Validating recipient: {to}")

    # Common step 3: Format the message (can be customized)
    def formatMessage(self, message):
        return message.strip()  # Trim spaces

    # Common step 4: Pre-send audit log
    def preSendAuditLog(self, to, formatted):
        print(f"Logging before send: {formatted} to {to}")

    # Hook for subclasses to implement custom message composition
    def composeMessage(self, formattedMessage):
        raise NotImplementedError("Subclass must implement composeMessage")

    # Hook for subclasses to implement custom message sending
    def sendMessage(self, to, message):
        raise NotImplementedError("Subclass must implement sendMessage")

    # Optional hook for analytics (can be overridden)
    def postSendAnalytics(self, to):
        print(f"Analytics updated for: {to}")


# Concrete class for email notifications
class EmailNotification(NotificationSender):

    # Implement message composition for email
    def composeMessage(self, formattedMessage):
        return f"<html><body><p>{formattedMessage}</p></body></html>"

    # Implement email sending logic
    def sendMessage(self, to, message):
        print(f"Sending EMAIL to {to} with content:\n{message}")


# Concrete class for SMS notifications
class SMSNotification(NotificationSender):

    # Implement message composition for SMS
    def composeMessage(self, formattedMessage):
        return f"[SMS] {formattedMessage}"

    # Implement SMS sending logic
    def sendMessage(self, to, message):
        print(f"Sending SMS to {to} with message: {message}")

    # Override optional hook for custom SMS analytics
    def postSendAnalytics(self, to):
        print(f"Custom SMS analytics for: {to}")


# Client code
if __name__ == "__main__":
    emailSender = EmailNotification()
    emailSender.send("john@example.com", "Welcome to TUF+!")

    print(" ")

    smsSender = SMSNotification()
    smsSender.send("9876543210", "Your OTP is 4567.")

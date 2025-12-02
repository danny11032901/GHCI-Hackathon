from twilio.rest import Client


class TwilioClient:
    def __init__(self, sid: str, token: str, sender: str):
        self.client = Client(sid, token)
        self.sender = sender

    def send_sms(self, to: str, message: str):
        return self.client.messages.create(
            body=message,
            from_=self.sender,
            to=to,
        )

    def call(self, to: str, url: str):
        return self.client.calls.create(
            to=to,
            from_=self.sender,
            url=url,
        )

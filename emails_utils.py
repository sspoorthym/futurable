"""
FutureAble AI — Email utility
Sends transactional emails via SMTP (works with Gmail, Outlook, Zoho, SendGrid SMTP, etc.)

Required environment variables:
    SMTP_HOST      e.g. smtp.gmail.com
    SMTP_PORT      e.g. 587
    SMTP_USER      your sending email address
    SMTP_PASS      app password / SMTP key
    FROM_EMAIL     (optional) defaults to SMTP_USER
    FROM_NAME      (optional) defaults to "FutureAble AI"

If SMTP is not configured, functions silently no-op (so the app keeps working in dev).
"""

import os
import smtplib
import ssl
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formataddr


def _smtp_configured() -> bool:
    return all(os.getenv(k) for k in ("SMTP_HOST", "SMTP_PORT", "SMTP_USER", "SMTP_PASS"))


def send_email(to_email: str, subject: str, html_body: str, text_body: str | None = None) -> tuple[bool, str]:
    """Send an HTML email. Returns (ok, message)."""
    if not _smtp_configured():
        return False, "SMTP not configured (set SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS)."

    host = os.getenv("SMTP_HOST")
    port = int(os.getenv("SMTP_PORT", "587"))
    user = os.getenv("SMTP_USER")
    pwd = os.getenv("SMTP_PASS")
    from_email = os.getenv("FROM_EMAIL", user)
    from_name = os.getenv("FROM_NAME", "FutureAble AI")

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = formataddr((from_name, from_email))
    msg["To"] = to_email

    if text_body:
        msg.attach(MIMEText(text_body, "plain", "utf-8"))
    msg.attach(MIMEText(html_body, "html", "utf-8"))

    try:
        context = ssl.create_default_context()
        if port == 465:
            with smtplib.SMTP_SSL(host, port, context=context, timeout=20) as s:
                s.login(user, pwd)
                s.sendmail(from_email, [to_email], msg.as_string())
        else:
            with smtplib.SMTP(host, port, timeout=20) as s:
                s.ehlo()
                s.starttls(context=context)
                s.login(user, pwd)
                s.sendmail(from_email, [to_email], msg.as_string())
        return True, "Email sent successfully."
    except Exception as e:
        return False, f"Email send failed: {e}"


def send_registration_email(name: str, email: str, role: str) -> tuple[bool, str]:
    """Send a polished welcome / registration confirmation email."""
    subject = "🎉 Welcome to FutureAble AI"
    html = f"""
    <div style="font-family:'Segoe UI',Arial,sans-serif;background:#F8FAFC;padding:30px;">
      <div style="max-width:600px;margin:auto;background:#FFFFFF;border-radius:20px;
                  box-shadow:0 10px 30px rgba(0,0,0,0.06);overflow:hidden;">
        <div style="background:linear-gradient(135deg,#2563EB,#8B5CF6);padding:30px;text-align:center;">
          <h1 style="color:#fff;margin:0;font-size:26px;">✨ FutureAble AI</h1>
          <p style="color:#E0E7FF;margin:6px 0 0;font-size:14px;">
            Career intelligence for every ability
          </p>
        </div>
        <div style="padding:30px;color:#0F172A;">
          <h2 style="margin-top:0;color:#0F172A;">Hi {name}, welcome aboard! 🎉</h2>
          <p style="color:#475569;line-height:1.6;">
            Your <b>FutureAble AI</b> account has been created successfully as a
            <span style="color:#2563EB;font-weight:600;">{role}</span>.
          </p>
          <p style="color:#475569;line-height:1.6;">
            You can now explore AI-powered career guidance, personalized roadmaps,
            skill assessments, scholarships, mock interviews, and a mental wellness hub —
            all crafted to help differently-abled learners thrive.
          </p>
          <div style="background:#F1F5F9;border-radius:12px;padding:16px;margin:20px 0;">
            <p style="margin:0;color:#0F172A;"><b>Account email:</b> {email}</p>
            <p style="margin:6px 0 0;color:#0F172A;"><b>Role:</b> {role}</p>
          </div>
          <div style="text-align:center;margin:28px 0 10px;">
            <a href="#" style="background:linear-gradient(135deg,#2563EB,#8B5CF6);
                color:#fff;text-decoration:none;padding:12px 26px;border-radius:30px;
                font-weight:600;display:inline-block;">
              🚀 Start Your Journey
            </a>
          </div>
          <p style="color:#94A3B8;font-size:12px;text-align:center;margin-top:30px;">
            If you didn't create this account, you can safely ignore this email.
          </p>
        </div>
        <div style="background:#0F172A;color:#94A3B8;text-align:center;padding:14px;font-size:12px;">
          © FutureAble AI · Empowering Ability with Intelligence
        </div>
      </div>
    </div>
    """
    text = (
        f"Hi {name},\n\n"
        f"Welcome to FutureAble AI! Your account has been created as {role}.\n"
        f"Email: {email}\n\n"
        "Log in to explore AI career guidance, roadmaps, scholarships, mock interviews, "
        "and the wellness hub.\n\n"
        "— The FutureAble AI Team"
    )
    return send_email(email, subject, html, text)

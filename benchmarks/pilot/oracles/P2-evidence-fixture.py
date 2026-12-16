"""Synthetic evidence calibration only; not a PDF parser or ingestion product.
Uses no real email, network, external package, or external project code.
"""
from email.message import EmailMessage
from email import policy
from email.parser import BytesParser
from hashlib import sha256


def digest(data):
    return sha256(data).hexdigest()


def raw_message(message_id, payload):
    msg = EmailMessage(policy=policy.SMTP)
    msg['From'] = 'sender@example.invalid'
    msg['To'] = 'receiver@example.invalid'
    msg['Message-ID'] = f'<{message_id}@example.invalid>'
    msg['Subject'] = 'Synthetic fixture'
    msg.set_content('Synthetic test only')
    msg.add_attachment(payload, maintype='application', subtype='pdf', filename='invoice.pdf')
    msg.set_boundary('fixture-mixed')
    return msg.as_bytes()


def parse(data):
    return BytesParser(policy=policy.default).parsebytes(data)


def pdf_leaves(msg):
    # Detect the MIME-labelled leaves only; this is not PDF validity checking.
    return [part for part in msg.walk() if not part.is_multipart() and part.get_content_type() == 'application/pdf']


# Arbitrary synthetic bytes, not actual valid PDFs.
p1 = b'%PDF-synthetic-A'
p2 = b'%PDF-synthetic-B'
a = raw_message('a', p1)
b = raw_message('b', p1)
c = raw_message('c', p2)
messages = [a, a, b, c]
mail_ids = [digest(m) for m in messages]
part_ids = [digest(pdf_leaves(parse(m))[0].get_payload(decode=True)) for m in messages]
assert len(set(mail_ids)) == 3
assert len(set(part_ids)) == 2
assert mail_ids[0] != mail_ids[2] and part_ids[0] == part_ids[2]
assert part_ids[0] != part_ids[3]
assert all(pdf_leaves(parse(m))[0].get_filename() == 'invoice.pdf' for m in messages)
print('PASS: four receive events, three distinct raw messages, two distinct attachment payloads')

# Nested multipart/signed shape; dummy signature is NOT a valid cryptographic signature.
inner = parse(a)
outer = EmailMessage(policy=policy.SMTP)
outer.set_type('multipart/signed')
outer.set_param('protocol', 'application/pkcs7-signature')
outer.set_boundary('fixture-signed')
outer.attach(inner)
sig = EmailMessage(policy=policy.SMTP)
sig.set_content(b'dummy-signature', maintype='application', subtype='pkcs7-signature')
outer.attach(sig)
parsed = parse(outer.as_bytes())
immediate = [p.get_content_type() for p in parsed.iter_attachments()]
recursive = pdf_leaves(parsed)
assert 'application/pdf' not in immediate
assert len(recursive) == 1 and recursive[0].get_payload(decode=True) == p1
print('PASS: immediate attachment iteration misses nested PDF leaf; recursive walk finds it')

# A derivative may differ in bytes even if its business identity is unchanged.
assert digest(p1) != digest(p1 + b'\nsynthetic derivative')
print('PASS: derivative byte identity differs; business identity alone cannot certify input provenance')

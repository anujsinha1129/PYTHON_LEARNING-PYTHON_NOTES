emails = ["test@gmail.com","hello123","abc.org","world@yahoo.com","student@outlook.org"]
valid= list(filter(lambda email: "@" in email and ("com" in email or "org" in email), emails))
print("Valid Emails:", valid)
domains = [email.split("@")[1].split(".")[0] for email in valid]
print("Domains:", domains)
frequency = {domain: domains.count(domain) for domain in set(domains)}
print("Domain Frequency:", frequency)
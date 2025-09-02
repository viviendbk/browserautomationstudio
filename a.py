def get_emails_from_file(filename):
    emails = set()
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            email = line.strip().split(':')[0]
            if '@' in email:
                emails.add(email)
    return emails

# Charger tous les emails à filtrer
emails_to_filter = set()
emails_to_filter.update(get_emails_from_file("ComptesMineur.txt"))
emails_to_filter.update(get_emails_from_file("ComptesBucheron.txt"))
emails_to_filter.update(get_emails_from_file("ComptesLvlUp.txt"))

# Filtrer les lignes de message.txt
with open("message (19).txt", 'r', encoding='utf-8') as infile, open("message_filtré.txt", 'w', encoding='utf-8') as outfile:
    for line in infile:
        email = line.strip().split(':')[0]
        if email not in emails_to_filter:
            outfile.write(line)

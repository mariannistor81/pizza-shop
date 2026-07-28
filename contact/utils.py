_DIACRITICS_MAP = str.maketrans({
    'ă': 'a', 'Ă': 'A',
    'â': 'a', 'Â': 'A',
    'î': 'i', 'Î': 'I',
    'ș': 's', 'Ș': 'S',
    'ş': 's', 'Ş': 'S',
    'ț': 't', 'Ț': 'T',
    'ţ': 't', 'Ţ': 'T',
})


def ascii_safe(text):
    """
    Emailurile trimise trebuie sa ramana strict ASCII: unele servere de mail
    trec la un encoding pe octeti (quoted-printable) cand apar diacritice,
    care rupe liniile lungi - inclusiv linkuri sau text important.
    """
    text = (text or '').translate(_DIACRITICS_MAP)
    return text.encode('ascii', 'ignore').decode('ascii')

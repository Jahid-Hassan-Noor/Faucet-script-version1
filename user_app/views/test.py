# amount1 = "1.0000000"
# amount2 = float(amount1)
# amount3 = int(amount2)
# amount4 = -90

# amount5 = amount3 + amount4
# amount6 = 0 - amount4
# print(amount1)
# print(amount3)
# print(amount5)
# print(amount6)

# scp offerwall.py noor@djangosoul.vps.webdock.cloud:~/soul/user_app/views
# systemctl restart claimcrypto.cc.gunicorn
level = 99
levelx = level - 1
levely = level + 1
# total_exp_required = 5 + 20*level*level + 5*(levelx)*level
total_exp_required = 5 + (level+1)*45 + 20*level*level + 5*(level-1)*level

print(total_exp_required)
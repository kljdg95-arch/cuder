import zipfile
z = zipfile.ZipFile(r"C:\Users\Void57i\Downloads\CUDER-site-payment-draft.zip")
data = z.read('assets/js/core.js')
open(r"C:\Users\Void57i\Downloads\CUDER Project\assets\js\core.js",'wb').write(data)
print('restored', len(data))

def main():
 import os,json
 print(json.dumps(dict(tool='Bazzite_OSTree_Rollback_CLI',load=os.getloadavg())))
if __name__=="__main__": main()

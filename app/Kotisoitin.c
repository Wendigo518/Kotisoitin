#ifndef UNICODE
#define UNICODE
#endif
#include <windows.h>
#include <wchar.h>
static wchar_t dir[32768], exe[32768], cmd[32768];
#include <string.h>
static const struct {wchar_t id[3];const wchar_t *message;} versions[]={
{L"fi",L"Virhe · Kotisoitin\nPura koko ZIP kirjoitettavaan kansioon ja käynnistä Kotisoitin.exe.\nVianhaku.cmd"},
{L"en",L"Error · Kotisoitin\nExtract the entire ZIP to a writable folder and run Kotisoitin.exe.\nVianhaku.cmd"},
{L"sv",L"Fel · Kotisoitin\nPacka upp hela ZIP-filen i en skrivbar mapp och kör Kotisoitin.exe.\nVianhaku.cmd"},
{L"da",L"Fejl · Kotisoitin\nPak hele ZIP-filen ud i en skrivbar mappe og kør Kotisoitin.exe.\nVianhaku.cmd"},
{L"de",L"Fehler · Kotisoitin\nDie gesamte ZIP-Datei in einen beschreibbaren Ordner entpacken und Kotisoitin.exe starten.\nVianhaku.cmd"},
{L"nl",L"Fout · Kotisoitin\nPak de hele ZIP uit in een beschrijfbare map en start Kotisoitin.exe.\nVianhaku.cmd"},
{L"fr",L"Erreur · Kotisoitin\nExtrayez tout le ZIP dans un dossier accessible en écriture et lancez Kotisoitin.exe.\nVianhaku.cmd"},
{L"es",L"Error · Kotisoitin\nExtrae todo el ZIP en una carpeta con permiso de escritura y ejecuta Kotisoitin.exe.\nVianhaku.cmd"},
{L"pt",L"Erro · Kotisoitin\nExtraia todo o ZIP para uma pasta com permissão de escrita e execute Kotisoitin.exe.\nVianhaku.cmd"},
{L"it",L"Errore · Kotisoitin\nEstrai tutto lo ZIP in una cartella scrivibile e avvia Kotisoitin.exe.\nVianhaku.cmd"},
{L"et",L"Viga · Kotisoitin\nPaki kogu ZIP kirjutatavasse kausta ja käivita Kotisoitin.exe.\nVianhaku.cmd"},
{L"lv",L"Kļūda · Kotisoitin\nIzpakojiet visu ZIP rakstāmā mapē un palaidiet Kotisoitin.exe.\nVianhaku.cmd"},
{L"lt",L"Klaida · Kotisoitin\nIšskleiskite visą ZIP į rašymui tinkamą aplanką ir paleiskite Kotisoitin.exe.\nVianhaku.cmd"},
{L"pl",L"Błąd · Kotisoitin\nRozpakuj cały ZIP do folderu z prawem zapisu i uruchom Kotisoitin.exe.\nVianhaku.cmd"},
{L"cs",L"Chyba · Kotisoitin\nRozbalte celý ZIP do složky s právem zápisu a spusťte Kotisoitin.exe.\nVianhaku.cmd"},
{L"sk",L"Chyba · Kotisoitin\nRozbaľte celý ZIP do priečinka s právom zápisu a spustite Kotisoitin.exe.\nVianhaku.cmd"},
{L"sl",L"Napaka · Kotisoitin\nCeloten ZIP razširite v zapisljivo mapo in zaženite Kotisoitin.exe.\nVianhaku.cmd"},
{L"hr",L"Pogreška · Kotisoitin\nRaspakirajte cijeli ZIP u mapu s pravom pisanja i pokrenite Kotisoitin.exe.\nVianhaku.cmd"},
{L"hu",L"Hiba · Kotisoitin\nBontsa ki a teljes ZIP-et írható mappába, majd indítsa el a Kotisoitin.exe fájlt.\nVianhaku.cmd"},
{L"ro",L"Eroare · Kotisoitin\nExtrage întreaga arhivă ZIP într-un dosar cu drept de scriere și pornește Kotisoitin.exe.\nVianhaku.cmd"},
{L"bg",L"Грешка · Kotisoitin\nРазархивирайте целия ZIP в папка с право на запис и стартирайте Kotisoitin.exe.\nVianhaku.cmd"},
{L"el",L"Σφάλμα · Kotisoitin\nΕξαγάγετε όλο το ZIP σε εγγράψιμο φάκελο και εκτελέστε το Kotisoitin.exe.\nVianhaku.cmd"},
{L"ga",L"Earráid · Kotisoitin\nBain an ZIP ar fad amach i bhfillteán inscríofa agus rith Kotisoitin.exe.\nVianhaku.cmd"},
{L"mt",L"Żball · Kotisoitin\nOħroġ il-ZIP kollu f’fowlder li tista’ tikteb fih u ħaddem Kotisoitin.exe.\nVianhaku.cmd"},
{L"ru",L"Ошибка · Kotisoitin\nРаспакуйте весь ZIP в папку с правом записи и запустите Kotisoitin.exe.\nVianhaku.cmd"},
{L"uk",L"Помилка · Kotisoitin\nРозпакуйте весь ZIP у папку з правом запису та запустіть Kotisoitin.exe.\nVianhaku.cmd"},
{L"zh",L"错误 · Kotisoitin\n请将整个 ZIP 解压到可写文件夹，然后运行 Kotisoitin.exe。\nVianhaku.cmd"},
{L"ko",L"오류 · Kotisoitin\n쓰기 가능한 폴더에 ZIP 전체를 풀고 Kotisoitin.exe를 실행하세요.\nVianhaku.cmd"},
{L"ja",L"エラー · Kotisoitin\n書き込み可能なフォルダーに ZIP 全体を展開し、Kotisoitin.exe を実行してください。\nVianhaku.cmd"},
{L"ar",L"خطأ · Kotisoitin\nفك ضغط ملف ZIP بالكامل في مجلد قابل للكتابة ثم شغّل Kotisoitin.exe.\nVianhaku.cmd"},
};
static int fail(void){
    wchar_t lang[LOCALE_NAME_MAX_LENGTH]={0};
    LCIDToLocaleName(MAKELCID(GetUserDefaultUILanguage(),SORT_DEFAULT),lang,LOCALE_NAME_MAX_LENGTH,0);
    if(dir[0] && dir[wcslen(dir)-1]==L'\\'){
        wcscpy(cmd,dir);wcscat(cmd,L"settings.json");
        HANDLE f=CreateFileW(cmd,GENERIC_READ,FILE_SHARE_READ,NULL,OPEN_EXISTING,FILE_ATTRIBUTE_NORMAL,NULL);
        if(f!=INVALID_HANDLE_VALUE){
            char json[4097]={0};DWORD n;
            if(ReadFile(f,json,4096,&n,NULL)){
                const char *p=strstr(json,"\"language\": \"");
                if(p && strlen(p)>=15 && p[15]=='"'){lang[0]=p[13];lang[1]=p[14];}
            }
            CloseHandle(f);
        }
    }
    const wchar_t *text=versions[1].message;
    for(int i=0;i<sizeof(versions)/sizeof(versions[0]);i++)
        if(!wcsncmp(versions[i].id,lang,2)){text=versions[i].message;break;}
    MessageBoxW(NULL,text,L"Kotisoitin 3.1.1",MB_OK|MB_ICONERROR);
    return 1;
}
int WINAPI wWinMain(HINSTANCE current,HINSTANCE prev,LPWSTR args,int show){
    DWORD n=GetModuleFileNameW(NULL,dir,32768);
    if(!n || n>=16000){dir[0]=0;return fail();}
    wchar_t *end=wcsrchr(dir,L'\\');
    if(!end)return fail();
    end[1]=0;
    wcscpy(exe,dir);wcscat(exe,L"app\\python.exe");
    wcscpy(cmd,dir);wcscat(cmd,L"app\\soitin.py");
    if(GetFileAttributesW(exe)==INVALID_FILE_ATTRIBUTES || GetFileAttributesW(cmd)==INVALID_FILE_ATTRIBUTES)
        return fail();
    wcscpy(cmd,L"\"");wcscat(cmd,exe);wcscat(cmd,L"\" -B \"");wcscat(cmd,dir);wcscat(cmd,L"app\\soitin.py\"");
    if(!wcscmp(args,L"--tray"))wcscat(cmd,L" --tray");
    STARTUPINFOW si={0};si.cb=sizeof(si);
    PROCESS_INFORMATION pi={0};
    if(!CreateProcessW(exe,cmd,NULL,NULL,FALSE,CREATE_NO_WINDOW,NULL,dir,&si,&pi))
        return fail();
    CloseHandle(pi.hThread);
    DWORD code=0;
    if(WaitForSingleObject(pi.hProcess,6000)==WAIT_OBJECT_0)GetExitCodeProcess(pi.hProcess,&code);
    CloseHandle(pi.hProcess);
    return code?fail():0;
}

package com.example.javaAPI.scheduler;

import org.springframework.stereotype.Service;

/**
 * PythonExcutor
 * 
 */
@Service 
public class PythonExecutor {

    //單純概念，實際會需要補上輸出日誌讀取、逾時控制和中斷處理
    //另外還會需要java程式需要設定正確的工作目錄才能找到docker-compose.yml
    public void execute() {
        
        ProcessBuilder builder = new ProcessBuilder(
            "docker",
            "compose",
            "run",
            "--rm",
            "python-srcaper"
        );
        builder.redirectErrorStream(true);

        try {
            Process process = builder.start();

            int exitCode = process.waitFor();

            if(exitCode != 0) {
                throw new RuntimeException(
                    "Python 資料擷取執行失敗，Exit Code: " + exitCode
                );
            }
        } catch(Exception e) {
            throw new RuntimeException(
                "無法執行 Python 資料擷取城市"
            );
        }
    }

}

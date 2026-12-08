package com.example.javaAPI.Service;

import java.util.List;

import org.springframework.stereotype.Service;

import com.example.javaAPI.Entity.ExchangeRate;
import com.example.javaAPI.Repository.ExchangeRateRepository;
import com.example.javaAPI.dto.ExchangeRateDTO;

import lombok.RequiredArgsConstructor;

@Service 
@RequiredArgsConstructor 
public class ExchangeRateService {
    private final ExchangeRateRepository exchangeRateRepo;


    public List<ExchangeRateDTO> findAllByCurrency(String currency) {
        List<ExchangeRate> list = exchangeRateRepo.findAllByCurrency(currency);
        return list.stream().map(this::toDTO).toList();
    }

    // 多條件找尋特定日期與特定幣別的匯率
    // 並且可以依照不同欄位spot_selling、cash_selling的數值來做排序


    private ExchangeRateDTO toDTO(ExchangeRate ex) {
        return ExchangeRateDTO.create(
            ex.getCurrency(), 
            ex.getCashBuying(), 
            ex.getSpotBuying(),
            ex.getCashSelling(), 
            ex.getSpotSelling(), 
            ex.getFetchedAt());
    }
}

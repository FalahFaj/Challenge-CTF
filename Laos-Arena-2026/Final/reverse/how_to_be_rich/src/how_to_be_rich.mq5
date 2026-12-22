#property copyright "JustAnotherDailyTraderThatHappenToBeAbleToCode"
#property link      "https://www.mql5.com"
#property version   "1.4"

#include <Trade\Trade.mqh>

//+------------------------------------------------------------------+
//| Expert initialization function                                   |
//+------------------------------------------------------------------+

input group "========= Challenge ========="
string Inputkey           = "th1s_1s_th3_p14c3_t0_tr4d3_a411c6c6b3b06525"; // Enter License Key
input  string questAnswer = "QuestAnswer";                     // Enter the quest answer here  
string broker             = "MY_SECRET_BROKER";
double initialBalance     = 0;
double currentBalance     = 0;
string lp                 = "64421398018798881436823599938334458621713128999696529633052986431849125347209";
string lq                 = "108861860070295438599619515356021030629423324596211375629609285069191510518421";
string lsecret            = "BGTRjUbMvtk/5vTlEG3r6WQ+6pv25eMUNDk9Q9AUuUanlU1pfzdzS7GCwEs/Wqf4JBvcHk5SPFznObsLBwEjtQ==";

//--- Input Parameters
input group "========= Trading Parameter ========="
input double   LotSize       = 0.1;    // Fixed lot size
input double   RiskRatio     = 1.5;    // Stop Loss as ATR multiple
input double   RewardRatio   = 2.0;    // Take Profit as ATR multiple
      int      MAPeriod1     = 50;     // Fast EMA Period
      int      MAPeriod2     = 200;    // Slow EMA PeriodFrom Hex
input int      RSIPeriod     = 14;     // RSI Period
input int      RSIOverbought = 70;     // Overbought level
input int      RSIOversold   = 30;     // Oversold level
      int      ATRPeriod     = 12;     // ATR Period
input double   ATRMultiplier = 1.0;    // Volatility threshold multiplier

//--- Indicator handles
int ema1_handle;
int ema2_handle;
int rsi_handle;
int atr_handle;
int atr_smooth_handle; // For ATR moving average

//--- Trading object
CTrade trade;
string sa = "r3v3r53_3ng1n33r1ng_15_4_v3ry_c200l_m1nd53t";
string sb = "n3v3r_5t0p_23v3r51ng_th3_3x5_b1n4r135_f1l35";
string sc = "mql5_m3m0ry_4n4ly515_15_v3ry_1nt3r35t1ng!!";
string sd = "x0r_k3y_15_ju5t_4_51mpl3_m45k_f0r_y0ur_d4t";
string se = "u5e_x0r_k3y_d3f5a28e019c4b6d3e8f7a1b0c9d8e7";
string sf = "d0_n0t_h4rdc0d3_53cr3t5_1n_th3_3x5_f1l3_3v3r";
string sg = "gh1dr4_4nd_1d4_pr0_4r3_y0ur_b35t_fr13nd5_07";
string sh = "byp455_th3_ch3ck_53cur1ty_pr0t0c0l5_f45t3r";
string si = "S3cr3t_K3y_9824710563189475120491823491823";
string sj = "k3y_15_m1s5ing_1_byt3s689475120491823491823";

//license check variable

bool CheckLicense(string key)
{
    uchar xor_bytes[];
    string text = key;
    uchar text_bytes[]; int lenx = StringLen(text);
    StringToCharArray(text, text_bytes, 0, lenx, CP_UTF8);  
    StringToCharArray(sd+"4", xor_bytes, 0, lenx, CP_UTF8);    
    uchar result_bytes[]; ArrayResize(result_bytes, lenx);
    for(int i = 0; i < lenx; i++) result_bytes[i] = text_bytes[i] ^ xor_bytes[i];
    string result = "";
    for(int i = 0; i < lenx; i++) result = result + StringFormat("%02x",result_bytes[i]);
     
    if (result == "4c5c056b1206263c59063c012a411c6c6b3b06525d1d1c02335e506a086f02032d3948424006000a040315") return true;
   return false;
}

//+------------------------------------------------------------------+
//| Convert single hex character to nibble value                     |
//+------------------------------------------------------------------+
uchar HexCharToNibble(ushort c)
{
   if(c >= '0' && c <= '9') return (uchar)(c - '0');
   if(c >= 'a' && c <= 'f') return (uchar)(c - 'a' + 10);
   if(c >= 'A' && c <= 'F') return (uchar)(c - 'A' + 10);
   return 0;
}

//+------------------------------------------------------------------+
//| Convert Hex string into a uchar byte array                       |
//+------------------------------------------------------------------+
bool HexToBytes(string hexStr, uchar &outArray[])
{
   int len = StringLen(hexStr);
   if(len % 2 != 0) return false;
   
   ArrayResize(outArray, len / 2);
   for(int i = 0; i < len; i += 2)
   {
      ushort c1 = StringGetCharacter(hexStr, i);
      ushort c2 = StringGetCharacter(hexStr, i + 1);
      outArray[i / 2] = (uchar)((HexCharToNibble(c1) << 4) | HexCharToNibble(c2));
   }
   return true;
}

//+------------------------------------------------------------------+
//| XOR two Hex strings and print the decoded string                 |
//+------------------------------------------------------------------+
void PrintFlag()
{
   // 43 bytes representing rand1
   uchar bytes1[] = {
      0x89, 0x0b, 0xfe, 0x46, 0xc2, 0xed, 0xcb, 0x08,
      0x67, 0xc1, 0xe6, 0xbd, 0x53, 0xd9, 0x5b, 0x2a,
      0x66, 0xb6, 0xd8, 0x47, 0xd0, 0xb8, 0xdf, 0xf3,
      0xb3, 0x5f, 0x7f, 0x5b, 0x3b, 0x5f, 0x1f, 0x35,
      0x15, 0x55, 0x35, 0x5f, 0x1f, 0x3b, 0x1b, 0x5f,
      0x3f, 0x89, 0x0b
   };

   // 43 bytes representing rand2
   uchar bytes2[] = {
      0xff, 0x70, 0xf6, 0x4a, 0x83, 0xb5, 0xc2, 0x5e,
      0x69, 0x91, 0xe8, 0xf5, 0x36, 0x91, 0x52, 0x66,
      0x03, 0xbf, 0x9a, 0x48, 0xb5, 0xe0, 0x90, 0xfd,
      0xfd, 0x3a, 0x26, 0x13, 0x35, 0x06, 0x4e, 0x50,
      0x6a, 0x2e, 0x50, 0x11, 0x57, 0x35, 0x45, 0x54,
      0x6b, 0x8a, 0x4c
   };
   uchar bytes3[] = {0x3A};
   /*
   if(!HexToBytes(hex1, bytes1) || !HexToBytes(hex2, bytes2))
   {
      Print("Error: Invalid Hex string length (must be even length).");
      return;
   }
   */
   int minLen = MathMin(ArraySize(bytes1), ArraySize(bytes2));
   uchar result[];
   ArrayResize(result, minLen);
   for(int i = 0; i < minLen; i++)
   {
      result[i] = (uchar)(bytes1[i] ^ bytes2[i]);
   }
   for(int i = 0; i < minLen; i++)
   {
      result[i] = (uchar)(result[i] ^ bytes3[0]);
   }
     
   string decodedString = CharArrayToString(result, 0, minLen, CP_ACP);
   Print("[LA26] Flag: ", decodedString);
}

void OnTimer()
{
    Print("[Chall] Step 1: Bypass License Check.");
    if (!CheckLicense(Inputkey))
    {
        Print("[LA26] : License Check failed ! Wrong license is used! You need to input the correct License Key!");
        Print("[LA26] : Oh wait! How!");
        return;
    }
    Print("License Check OK!");
    Print("[Chall] Step 2: Bypass Broker Lock.");

    Print("Your broker is ", broker);
    if (StringFind(broker,"FB5",0)>=0 || StringFind(broker,"Exnesz",0)>=0)
    {
        Print("[LA26] : Broker check passed!");
    }
    else 
    {
        Print("[LA26] : Broker is not FB5 or Exnesz !");
        Print("[LA26] : In order this challenge to work, you (do not) need to create demo account using this link:");
        Print("[LA26] : FBS: https://fbs.partners/?ibl=848023&ibp=33280718");
        Print("[LA26] : Exness: https://one.exnesstrack.org/a/usvyqw606i");
        return;
    }
    Print("[Chall] Step 3: Solve the Quest. If you solve this you can go anywhere in the Galaxy");
    Print("Ford P recently able to retrieve a secret vault in Vogons Headquarter. Can you solve");
    Print("the misterious content on the vault? Here it is:");
    Print("  p = ", lp);
    Print("  q = ", lq);
    Print("  e = Earth common numbers");
    Print("  secret = ", lsecret);
    string text = "34"; uchar key_bytes[] = {0x07, 0x06}; uchar text_bytes[]; int lenx = StringLen(text);
    StringToCharArray(text, text_bytes, 0, lenx, CP_UTF8);   
    uchar result_bytes[]; ArrayResize(result_bytes, lenx);
    for(int i = 0; i < lenx; i++) result_bytes[i] = text_bytes[i] ^ key_bytes[i];
    //string result = CharArrayToString(result_bytes, 0, lenx, CP_UTF8);   

    if (questAnswer==CharArrayToString(result_bytes, 0, lenx, CP_UTF8))
    {
        Print("Unwitting Earthling Arthur Dent is rescued by his alien friend Ford Prefect seconds before Earth is vaporized by the bureaucratic Vogons to make way for a hyperspace bypass.");
        Print("The Voyage: Arthur and Ford hitch a ride aboard the Heart of Gold, a ship powered by an Infinite Improbability Drive, crewed by two-headed Galactic President Zaphod Beeblebrox, fellow Earth survivor Trillian, and Marvin, a chronically depressed robot.");
        Print("The Quest: The crew sets off across the cosmos to find the mythical planet Magrathea, searching for the ultimate mystery of existence.");
        Print("The Supercomputer: They discover the story of Deep Thought, a supercomputer built millions of years prior by a race of hyper-intelligent beings specifically to calculate the meaning of life.");
        Print("After 7.5 million years of computation, Deep Thought finally delivers the definitive, calculated Answer to the Ultimate Question of Life, the Universe, and Everything!");
    }
    else return;
    Print("[Chall] Step 4: Now Trade! If you win a trade and profit >= $1.000, I will give you the flag.");   
    currentBalance = AccountInfoDouble(ACCOUNT_BALANCE); 
    if (currentBalance - initialBalance >=1000) PrintFlag();
}

int OnInit()
{
    initialBalance = AccountInfoDouble(ACCOUNT_BALANCE);
    currentBalance = AccountInfoDouble(ACCOUNT_BALANCE);
    broker = AccountInfoString(ACCOUNT_COMPANY);
    
    Print("This is a CTF Reverse Engineering challenge. Not a Financial Advise. I don't ask you to trade.");
    Print("But, if you do trade, just friendly reminder, please trade wisely and do your own research.");
    EventSetTimer(60);
    
    if (!CheckLicense(Inputkey))
    {
      Print("[LA26] : License Check failed!!");
    }
    Print("Please wait! Updating status every 60s");
    
    
    // Create indicator handles
   ema1_handle = iMA(_Symbol, _Period, MAPeriod1, 0, MODE_EMA, PRICE_CLOSE);
   ema2_handle = iMA(_Symbol, _Period, MAPeriod2, 0, MODE_EMA, PRICE_CLOSE);
   rsi_handle = iRSI(_Symbol, _Period, RSIPeriod, PRICE_CLOSE);
   atr_handle = iATR(_Symbol, _Period, ATRPeriod);
   atr_smooth_handle = iMA(_Symbol, _Period, ATRPeriod, 0, MODE_SMA, PRICE_MEDIAN);
   
   // Error checking
   if(ema1_handle == INVALID_HANDLE || ema2_handle == INVALID_HANDLE || 
      rsi_handle == INVALID_HANDLE || atr_handle == INVALID_HANDLE || 
      atr_smooth_handle == INVALID_HANDLE) {
      Print("Failed to create indicator handles. Error: ", GetLastError());
      return INIT_FAILED;
   }
    
    return(INIT_SUCCEEDED);
}

//+------------------------------------------------------------------+
//| Expert deinitialization function                                 |
//+------------------------------------------------------------------+
void OnDeinit(const int reason)
  {
   // Release indicator handles
   IndicatorRelease(ema1_handle);
   IndicatorRelease(ema2_handle);
   IndicatorRelease(rsi_handle);
   IndicatorRelease(atr_handle);
   IndicatorRelease(atr_smooth_handle);  
  }
//+------------------------------------------------------------------+
//| Expert tick function                                             |
//+------------------------------------------------------------------+
void OnTick()
  {
   bool tradeEnabled = false;
   if (CheckLicense(Inputkey))
     if (StringFind(broker,"FB5",0)>=0 || StringFind(broker,"Exnesz",0)>=0)
     {
         string text = "34"; uchar key_bytes[] = {0x07, 0x06}; uchar text_bytes[]; int lenx = StringLen(text);
         StringToCharArray(text, text_bytes, 0, lenx, CP_UTF8);   
         uchar result_bytes[]; ArrayResize(result_bytes, lenx);
         for(int i = 0; i < lenx; i++) result_bytes[i] = text_bytes[i] ^ key_bytes[i];
   
         if (questAnswer==CharArrayToString(result_bytes, 0, lenx, CP_UTF8))
            tradeEnabled = true;
     }

   // Check if we already have an open position
   if(PositionsTotal() > 0) return;
   
   // Get latest indicator values
   double ema1[], ema2[], rsi[], atr[], atr_smooth[];
   ArraySetAsSeries(ema1, true);
   ArraySetAsSeries(ema2, true);
   ArraySetAsSeries(rsi, true);
   ArraySetAsSeries(atr, true);
   ArraySetAsSeries(atr_smooth, true);
   
   if(CopyBuffer(ema1_handle, 0, 0, 3, ema1) < 3 ||
      CopyBuffer(ema2_handle, 0, 0, 3, ema2) < 3 ||
      CopyBuffer(rsi_handle, 0, 0, 3, rsi) < 3 ||
      CopyBuffer(atr_handle, 0, 0, 3, atr) < 3 ||
      CopyBuffer(atr_smooth_handle, 0, 0, 3, atr_smooth) < 3) {
      return;
   }
   
   // Current values
   double current_ema1  = ema1[0];
   double current_ema2  = ema2[0];
   double prev_ema1     = ema1[1];
   double prev_ema2     = ema2[1];
   
   double current_rsi   = rsi[0];
   double prev_rsi      = rsi[1];
   
   double current_atr   = atr[0];
   double avg_atr       = atr_smooth[1]; // Use previous bar's average
   
   //--- VOLATILITY CHECK: Is market calm?
   bool isCalmMarket = (current_atr < avg_atr * ATRMultiplier);
   if(!isCalmMarket) {
      Comment("Market too volatile! ATR: ", DoubleToString(current_atr, 4), 
              " | Avg ATR: ", DoubleToString(avg_atr, 4));
      return;
   }
   
   //--- Check for LONG conditions
   // Trend: EMA 50 > EMA 200 (Uptrend)
   bool trendUp = (current_ema1 > current_ema2) && (prev_ema1 > prev_ema2);
   // RSI crossing above 30 (exiting oversold)
   bool rsiBuySignal = (prev_rsi < RSIOversold) && (current_rsi > RSIOversold);
   
   //--- Check for SHORT conditions
   // Trend: EMA 50 < EMA 200 (Downtrend)
   bool trendDown = (current_ema1 < current_ema2) && (prev_ema1 < prev_ema2);
   // RSI crossing below 70 (exiting overbought)
   bool rsiSellSignal = (prev_rsi > RSIOverbought) && (current_rsi < RSIOverbought);
   
   //--- Execute trades
   if (tradeEnabled)
   {
     if(trendUp && rsiBuySignal) {
        OpenTrade(ORDER_TYPE_BUY, current_atr);
        Print("LONG signal triggered! RSI: ", DoubleToString(current_rsi, 2));
     }
     else if(trendDown && rsiSellSignal) {
        OpenTrade(ORDER_TYPE_SELL, current_atr);
        Print("SHORT signal triggered! RSI: ", DoubleToString(current_rsi, 2));
     }
   }
   // Display info on chart
   string status = "Status : ";
   if (tradeEnabled)  status = "AUTO TRADING ENABLED";
   if (!tradeEnabled) status = "AUTO TRADING DISABLED";
   Comment("EMA50: ", DoubleToString(current_ema1, 4), "\n",
           "EMA200: ", DoubleToString(current_ema2, 4), "\n",
           "RSI: ", DoubleToString(current_rsi, 2), "\n",
           "ATR: ", DoubleToString(current_atr, 4), " (Avg: ", DoubleToString(avg_atr, 4), ")\n",
           "Market: ", isCalmMarket ? "CALM ✅ \n" : "VOLATILE ❌ \n",
           "Status : ", status);
  }
//+------------------------------------------------------------------+
//| Trade function                                                   |
//+------------------------------------------------------------------+
void OnTrade()
  {
//---
   
  }
//+------------------------------------------------------------------+
//| Tester function                                                  |
//+------------------------------------------------------------------+
double OnTester()
  {
//---
   double ret=0.0;
//---

//---
   return(ret);
  }
//+------------------------------------------------------------------+
//+------------------------------------------------------------------+
//| Open trade function                                              |
//+------------------------------------------------------------------+
void OpenTrade(ENUM_ORDER_TYPE order_type, double atr_value) {
   // Calculate Stop Loss and Take Profit
   double sl_distance = atr_value * RiskRatio;
   double tp_distance = atr_value * RewardRatio;
   
   double price = 0;
   double sl = 0;
   double tp = 0;
   
   if(order_type == ORDER_TYPE_BUY) {
      price = SymbolInfoDouble(_Symbol, SYMBOL_ASK);
      sl = price - sl_distance;
      tp = price + tp_distance;
      trade.Buy(LotSize, _Symbol, price, sl, tp, "EMA RSI Buy");
   }
   else if(order_type == ORDER_TYPE_SELL) {
      price = SymbolInfoDouble(_Symbol, SYMBOL_BID);
      sl = price + sl_distance;
      tp = price - tp_distance;
      trade.Sell(LotSize, _Symbol, price, sl, tp, "EMA RSI Sell");
   }
   
   // Check for errors
   if(trade.ResultRetcode() != TRADE_RETCODE_DONE) {
      Print("Trade failed: ", trade.ResultRetcodeDescription());
   } else {
      Print("Trade opened successfully! Order ID: ", trade.ResultOrder());
   }
}

//+------------------------------------------------------------------+
//| Custom function to get ATR average (fallback)                    |
//+------------------------------------------------------------------+
double GetATRAverage(int bars) {
   double atr_sum = 0;
   double atr_values[];
   ArraySetAsSeries(atr_values, true);
   
   if(CopyBuffer(atr_handle, 0, 0, bars, atr_values) < bars) {
      return 0;
   }
   
   for(int i = 0; i < bars; i++) {
      atr_sum += atr_values[i];
   }
   return atr_sum / bars;
}
//+------------------------------------------------------------------+
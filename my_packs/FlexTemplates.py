MenuFlex = {
  "type": "bubble",
  "body": {
    "type": "box",
    "layout": "vertical",
    "contents": [
      {
        "type": "text",
        "text": "群組功能列表",
        "weight": "bold",
        "size": "xl"
      }
    ]
  },
  "footer": {
    "type": "box",
    "layout": "vertical",
    "spacing": "sm",
    "contents": [
      {
        "type": "button",
        "style": "link",
        "height": "sm",
        "action": {
          "type": "message",
          "label": "綁定群組",
          "text": "/綁定群組"
        }
      },
      {
        "type": "button",
        "style": "link",
        "height": "sm",
        "action": {
          "type": "message",
          "label": "解除綁定群組",
          "text": "/解除綁定"
        }
      },
      {
        "type": "button",
        "style": "link",
        "height": "sm",
        "action": {
          "type": "message",
          "label": "顯示已綁定群組",
          "text": "/已綁定的群組"
        }
      },
      {
        "type": "button",
        "style": "link",
        "height": "sm",
        "action": {
          "type": "clipboard",
          "label": "群組ID指令",
          "clipboardText": "/群組ID"
        }
      }
    ],
    "flex": 0,
    "borderWidth": "none",
    "cornerRadius": "none"
  }
}
'''Flex json template for showing group linking and unlinking'''

GroupFuncDescFlex = {
  "type": "bubble",
  "body": {
    "type": "box",
    "layout": "vertical",
    "contents": [
      {
        "type": "text",
        "text": "群組功能說明",
        "weight": "bold",
        "size": "xxl",
        "margin": "md"
      },
      {
        "type": "separator",
        "margin": "xxl"
      },
      {
        "type": "box",
        "layout": "vertical",
        "margin": "xxl",
        "spacing": "sm",
        "contents": [
          {
            "type": "box",
            "layout": "vertical",
            "contents": [
              {
                "type": "text",
                "text": "綁定群組",
                "size": "lg",
                "color": "#555555",
                "flex": 0,
                "weight": "bold"
              },
              {
                "type": "text",
                "text": "本機器人可依據接受的群組ID進行綁定，綁定後即可自動偵測受綁定的群組聊天內容，是否包含詐騙、個資、釣魚網站、可疑Line ID與謠言。在偵測到任一以上訊息時，將會推送尋息給使用者需要當新的訊息。",
                "size": "md",
                "color": "#555555",
                "flex": 0,
                "wrap": True,
                "margin": "none",
                "offsetStart": "none"
              }
            ]
          },
          {
            "type": "box",
            "layout": "vertical",
            "contents": [
              {
                "type": "text",
                "text": "綁定步驟",
                "size": "lg",
                "color": "#555555",
                "flex": 0,
                "weight": "bold"
              },
              {
                "type": "text",
                "text": "操作過程中，您隨時可以透過圖文選單中的 \"取消操作\" 按鈕取消動作。",
                "wrap": True
              },
              {
                "type": "box",
                "layout": "horizontal",
                "contents": [
                  {
                    "type": "text",
                    "text": "1. 圖文選單點選",
                    "offsetStart": "none"
                  },
                  {
                    "type": "text",
                    "text": "\"群組功能列表\"",
                    "align": "end"
                  }
                ]
              },
              {
                "type": "box",
                "layout": "horizontal",
                "contents": [
                  {
                    "type": "text",
                    "text": "2. 點選訊息按鈕",
                    "offsetStart": "none"
                  },
                  {
                    "type": "text",
                    "text": "\"綁定群組\"",
                    "align": "end"
                  }
                ]
              },
              {
                "type": "box",
                "layout": "horizontal",
                "contents": [
                  {
                    "type": "text",
                    "text": "3. 點選下方連結並複製指令",
                    "offsetStart": "none"
                  }
                ]
              },
              {
                "type": "box",
                "layout": "vertical",
                "contents": [
                  {
                    "type": "button",
                    "action": {
                      "type": "clipboard",
                      "label": "群組ID指令",
                      "clipboardText": "/群組ID"
                    }
                  }
                ]
              },
              {
                "type": "box",
                "layout": "horizontal",
                "contents": [
                  {
                    "type": "text",
                    "text": "4. 至群組訊息發送指令並取得回應碼",
                    "offsetStart": "none"
                  }
                ]
              },
              {
                "type": "box",
                "layout": "horizontal",
                "contents": [
                  {
                    "type": "text",
                    "text": "5. 貼上回應碼並傳送給機器人",
                    "offsetStart": "none"
                  }
                ]
              },
              {
                "type": "box",
                "layout": "horizontal",
                "contents": [
                  {
                    "type": "text",
                    "text": "6. 完成綁定"
                  }
                ]
              },
              {
                "type": "text",
                "text": "傳送ID給機器人後，會從兩種訊息中擇一回覆，綁定成功或是重新要求輸入群組ID。",
                "wrap": True,
                "margin": "md"
              },
              {
                "type": "text",
                "text": "若重新要求輸入的次數過多，請仔細檢查複製訊息的格式是否正確。",
                "wrap": True
              }
            ],
            "alignItems": "flex-start",
            "paddingStart": "none"
          },
          {
            "type": "separator",
            "margin": "xxl"
          },
          {
            "type": "box",
            "layout": "vertical",
            "contents": [
              {
                "type": "text",
                "text": "解除綁定群組",
                "size": "lg",
                "color": "#555555",
                "flex": 0,
                "weight": "bold"
              },
              {
                "type": "text",
                "size": "md",
                "color": "#555555",
                "flex": 0,
                "wrap": True,
                "margin": "none",
                "offsetStart": "none",
                "text": "輸入欲解除綁定的群組名稱即可解除群組綁定，不再向您傳送警告。"
              }
            ]
          },
          {
            "type": "box",
            "layout": "vertical",
            "contents": [
              {
                "type": "text",
                "text": "解除綁定步驟",
                "size": "lg",
                "color": "#555555",
                "flex": 0,
                "weight": "bold"
              },
              {
                "type": "text",
                "text": "操作過程中，您隨時可以透過圖文選單中的 \"取消操作\" 按鈕取消動作。",
                "wrap": True
              },
              {
                "type": "box",
                "layout": "horizontal",
                "contents": [
                  {
                    "type": "text",
                    "text": "1. 圖文選單點選",
                    "offsetStart": "none"
                  },
                  {
                    "type": "text",
                    "text": "\"群組功能列表\"",
                    "align": "end"
                  }
                ]
              },
              {
                "type": "box",
                "layout": "horizontal",
                "contents": [
                  {
                    "type": "text",
                    "text": "2. 點選訊息按鈕",
                    "offsetStart": "none"
                  },
                  {
                    "type": "text",
                    "text": "\"解除綁定群組\"",
                    "align": "end"
                  }
                ]
              },
              {
                "type": "box",
                "layout": "horizontal",
                "contents": [
                  {
                    "type": "text",
                    "text": "3. 輸入或貼上欲解除綁定的群組名稱",
                    "offsetStart": "none"
                  }
                ]
              },
              {
                "type": "box",
                "layout": "horizontal",
                "contents": [
                  {
                    "type": "text",
                    "text": "4. 完成解除群組的綁定"
                  }
                ]
              },
              {
                "type": "text",
                "text": "傳送群組名稱給機器人後，會從兩種訊息中擇一回覆，解除綁定成功或是不存在的群組。",
                "wrap": True,
                "margin": "md"
              },
              {
                "type": "text",
                "text": "若機器人多次回覆群組不存在，請仔細檢查群組名稱是否正確或是從群組功能列表中，選擇 \"顯示已綁定群組\"確認群組名稱。",
                "wrap": True
              }
            ],
            "alignItems": "flex-start",
            "paddingStart": "none"
          },
          {
            "type": "separator"
          },
          {
            "type": "box",
            "layout": "vertical",
            "contents": [
              {
                "type": "text",
                "text": "顯示已綁定群組步驟",
                "size": "lg",
                "color": "#555555",
                "flex": 0,
                "weight": "bold"
              },
              {
                "type": "box",
                "layout": "horizontal",
                "contents": [
                  {
                    "type": "text",
                    "text": "1. 圖文選單點選",
                    "offsetStart": "none"
                  },
                  {
                    "type": "text",
                    "text": "\"群組功能列表\"",
                    "align": "end"
                  }
                ]
              },
              {
                "type": "box",
                "layout": "horizontal",
                "contents": [
                  {
                    "type": "text",
                    "text": "2. 點選訊息按鈕",
                    "offsetStart": "none"
                  },
                  {
                    "type": "text",
                    "text": "\"顯示已綁定群組\"",
                    "align": "end",
                    "margin": "none",
                    "offsetStart": "none"
                  }
                ],
                "paddingEnd": "none",
                "spacing": "none"
              },
              {
                "type": "box",
                "layout": "horizontal",
                "contents": [
                  {
                    "type": "text",
                    "text": "3. 機器人將列出已綁定群組列表",
                    "offsetStart": "none"
                  }
                ]
              }
            ],
            "alignItems": "flex-start",
            "spacing": "none"
          },
          {
            "type": "box",
            "layout": "vertical",
            "contents": [
              {
                "type": "text",
                "text": "顯示已綁定群組",
                "size": "lg",
                "color": "#555555",
                "flex": 0,
                "weight": "bold"
              },
              {
                "type": "text",
                "size": "md",
                "color": "#555555",
                "flex": 0,
                "wrap": True,
                "margin": "none",
                "offsetStart": "none",
                "text": "列出您已綁定的群組列表。"
              }
            ]
          }
        ]
      }
    ]
  },
  "styles": {
    "footer": {
      "separator": True
    }
  }
}
'''Flex json template for showing group function descriptions
and steps.
'''

BotInfoFlex = {
  "type": "bubble",
  "body": {
    "type": "box",
    "layout": "vertical",
    "contents": [
      {
        "type": "text",
        "text": "關於ATS詐阻排",
        "weight": "bold",
        "size": "xxl",
        "margin": "md"
      },
      {
        "type": "box",
        "layout": "vertical",
        "margin": "xxl",
        "spacing": "sm",
        "contents": [
          {
            "type": "box",
            "layout": "vertical",
            "contents": [
              {
                "type": "text",
                "text": "目的",
                "size": "xl",
                "color": "#555555",
                "flex": 0,
                "weight": "bold"
              },
              {
                "type": "text",
                "text": "貼上參賽文件內容...",
                "size": "md",
                "color": "#555555",
                "flex": 0,
                "wrap": True,
                "margin": "none",
                "offsetStart": "none"
              }
            ]
          },
          {
            "type": "separator"
          },
          {
            "type": "box",
            "layout": "vertical",
            "contents": [
              {
                "type": "text",
                "text": "各功能說明",
                "size": "xl",
                "color": "#555555",
                "flex": 0,
                "weight": "bold"
              },
              {
                "type": "box",
                "layout": "vertical",
                "contents": [
                  {
                    "type": "text",
                    "text": "自動群組對話偵測",
                    "size": "lg",
                    "weight": "bold"
                  },
                  {
                    "type": "text",
                    "text": "若機器人偵測到以下五種訊息或對話，將會推送警告給有綁定群組的使用者。",
                    "wrap": True
                  },
                  {
                    "type": "box",
                    "layout": "vertical",
                    "contents": [
                      {
                        "type": "text",
                        "text": "1. 偵測詐騙訊息",
                        "offsetStart": "none"
                      },
                      {
                        "type": "text",
                        "text": "可從多則訊息中，檢查其對話內容是否為詐騙對話。本機器人會儲存群組中的聊天紀錄，並以多則對話，對話文字總數超過{30}字，作為樣本，預測詐騙對話的可能性。",
                        "align": "start",
                        "offsetStart": "none",
                        "wrap": True
                      }
                    ]
                  },
                  {
                    "type": "box",
                    "layout": "vertical",
                    "contents": [
                      {
                        "type": "text",
                        "text": "2. 偵測個資",
                        "offsetStart": "none"
                      },
                      {
                        "type": "text",
                        "text": "檢查每筆對話中，是否包含個資，或是對話中包含個資要求。",
                        "wrap": True
                      }
                    ]
                  },
                  {
                    "type": "box",
                    "layout": "vertical",
                    "contents": [
                      {
                        "type": "text",
                        "text": "3. 偵測釣魚網站",
                        "offsetStart": "none"
                      },
                      {
                        "type": "text",
                        "text": "檢查每筆對話中，是否包含釣魚網站。",
                        "wrap": True
                      }
                    ]
                  },
                  {
                    "type": "box",
                    "layout": "vertical",
                    "contents": [
                      {
                        "type": "text",
                        "text": "4. 偵測詐騙Line ID",
                        "offsetStart": "none"
                      },
                      {
                        "type": "text",
                        "text": "檢查每筆對話中，是否要求他人將可疑的Line ID加入為好友。",
                        "wrap": True
                      }
                    ]
                  },
                  {
                    "type": "box",
                    "layout": "vertical",
                    "contents": [
                      {
                        "type": "text",
                        "text": "5. 偵測謠言訊息",
                        "offsetStart": "none"
                      },
                      {
                        "type": "text",
                        "text": "檢查每筆對話中，是否散播謠言或不實資訊。",
                        "wrap": True
                      }
                    ]
                  }
                ]
              },
              {
                "type": "box",
                "layout": "vertical",
                "contents": [
                  {
                    "type": "text",
                    "text": "群組綁定功能",
                    "size": "lg",
                    "weight": "bold"
                  },
                  {
                    "type": "text",
                    "text": "本機器人可依據接受的群組ID進行綁定，綁定後即可自動偵測受綁定的群組聊天內容，是否包含詐騙、個資、釣魚網站、可疑Line ID與謠言。在偵測到任一以上訊息時，將會推送尋息給使用者需要當新的訊息。",
                    "wrap": True
                  },
                  {
                    "type": "text",
                    "text": "群組綁定解除後，機器人將不再向您傳送警告。",
                    "wrap": True,
                    "margin": "xxl"
                  }
                ]
              }
            ],
            "alignItems": "flex-start",
            "paddingStart": "none"
          },
          {
            "type": "separator"
          },
          {
            "type": "box",
            "layout": "vertical",
            "contents": [
              {
                "type": "text",
                "text": "資料來源",
                "size": "lg",
                "color": "#555555",
                "flex": 0,
                "weight": "bold"
              },
              {
                "type": "text",
                "text": "本機器人以內政部警政署提供之公開資料及作為依據，用於檢查釣魚網站、Line詐騙帳號",
                "wrap": True
              }
            ],
            "alignItems": "flex-start",
            "paddingStart": "none"
          }
        ]
      }
    ]
  },
  "styles": {
    "footer": {
      "separator": True
    }
  }
}
'''Flex json template for showing ATS Bot descriptions
and informations.'''

BotDesc = {
  "type": "bubble",
  "body": {
    "type": "box",
    "layout": "vertical",
    "contents": [
      {
        "type": "text",
        "text": "說明選單",
        "weight": "bold",
        "size": "xl"
      },
      {
        "type": "box",
        "layout": "vertical",
        "margin": "lg",
        "spacing": "sm",
        "contents": [
          {
            "type": "box",
            "layout": "baseline",
            "spacing": "sm",
            "contents": [
              {
                "type": "text",
                "text": "請選擇:",
                "color": "#aaaaaa",
                "size": "sm",
                "flex": 1
              }
            ]
          }
        ]
      },
      {
        "type": "separator"
      }
    ]
  },
  "footer": {
    "type": "box",
    "layout": "vertical",
    "spacing": "sm",
    "contents": [
      {
        "type": "button",
        "style": "link",
        "height": "sm",
        "action": {
          "type": "message",
          "label": "說明整體流程",
          "text": "/說明整體流程"
        }
      },
      {
        "type": "button",
        "style": "link",
        "height": "sm",
        "action": {
          "type": "message",
          "label": "如何綁定群組",
          "text": "/如何綁定群組"
        }
      },
      {
        "type": "button",
        "style": "link",
        "height": "sm",
        "action": {
          "type": "message",
          "label": "如何解除群組",
          "text": "/如何綁定群組"
        }
      }
    ],
    "flex": 0
  }
}
'''
Flex json template for showing button menu to
show steps.
'''

AlertMessageFlex = {
  "type": "bubble",
  "body": {
    "type": "box",
    "layout": "vertical",
    "contents": [
      {
        "type": "text",
        "text": "群組訊息警告",
        "weight": "bold",
        "size": "xxl",
        "margin": "md"
      },
      {
        "type": "box",
        "layout": "vertical",
        "margin": "xxl",
        "spacing": "sm",
        "contents": [
          {
            "type": "box",
            "layout": "vertical",
            "contents": [
              {
                "type": "text",
                "text": "從\"老王報名牌\"",
                "size": "lg",
                "color": "#555555",
                "flex": 0,
                "weight": "bold",
                "style": "normal",
                "margin": "none",
                "wrap": True
              },
              {
                "type": "text",
                "text": "群組中偵測到：",
                "size": "lg",
                "color": "#555555",
                "flex": 0,
                "weight": "bold",
                "style": "normal",
                "margin": "none",
                "wrap": True
              }
            ]
          },
          {
            "type": "box",
            "layout": "vertical",
            "contents": [
              {
                "type": "text",
                "text": "個資偵測",
                "size": "lg",
                "color": "#555555",
                "flex": 0,
                "weight": "bold",
                "style": "normal"
              },
              {
                "type": "text",
                "text": "警告訊息",
                "wrap": True
              },
              {
                "type": "separator",
                "margin": "md"
              }
            ],
            "margin": "md"
          },
          {
            "type": "box",
            "layout": "vertical",
            "contents": [
              {
                "type": "text",
                "text": "詐騙網站偵測",
                "size": "lg",
                "color": "#555555",
                "flex": 0,
                "weight": "bold",
                "style": "normal"
              },
              {
                "type": "text",
                "text": "警告訊息",
                "wrap": True
              },
              {
                "type": "separator",
                "margin": "md"
              }
            ]
          },
          {
            "type": "box",
            "layout": "vertical",
            "contents": [
              {
                "type": "text",
                "text": "可疑 Line ID 偵測",
                "size": "lg",
                "color": "#555555",
                "flex": 0,
                "weight": "bold",
                "style": "normal"
              },
              {
                "type": "text",
                "text": "警告訊息",
                "wrap": True
              },
              {
                "type": "separator",
                "margin": "md"
              }
            ]
          },
          {
            "type": "box",
            "layout": "vertical",
            "contents": [
              {
                "type": "text",
                "text": "謠言偵測",
                "size": "lg",
                "color": "#555555",
                "flex": 0,
                "weight": "bold",
                "style": "normal"
              },
              {
                "type": "text",
                "text": "警告訊息",
                "wrap": True
              },
              {
                "type": "separator",
                "margin": "md"
              }
            ]
          },
          {
            "type": "box",
            "layout": "vertical",
            "contents": [
              {
                "type": "text",
                "text": "詐騙偵測",
                "size": "lg",
                "color": "#555555",
                "flex": 0,
                "weight": "bold",
                "style": "normal",
                "margin": "none"
              },
              {
                "type": "text",
                "text": "警告訊息",
                "wrap": True
              }
            ]
          }
        ]
      }
    ]
  },
  "styles": {
    "footer": {
      "separator": True
    }
  }
}
'''
Flex json template for showing
alert message to users.

Path
----------
Title:
    AlertMessageFlex['body']['contents'][0]['text']
Group Name:
    AlertMessageFlex['body']['contents'][1]['contents'][0]['contents'][0]['text']
PD Message:
    AlertMessageFlex['body']['contents'][1]['contents'][1]['contents'][1]['text']
Scam URL Message:
    AlertMessageFlex['body']['contents'][1]['contents'][2]['contents'][1]['text']
Sus Line ID Message:
    AlertMessageFlex['body']['contents'][1]['contents'][3]['contents'][1]['text']
Rumor Message:
    AlertMessageFlex['body']['contents'][1]['contents'][4]['contents'][1]['text']
Scam Message:
    AlertMessageFlex['body']['contents'][1]['contents'][5]['contents'][1]['text']
'''

AlertMessageFlexPath = {
    'Group Name': "['body']['contents'][1]['contents'][0]['contents'][0]['text']",
    'PD Message': "['body']['contents'][1]['contents'][1]['contents'][1]['text']",
    'Scam URL Message': "['body']['contents'][1]['contents'][2]['contents'][1]['text']",
    'Sus Line ID Message': "['body']['contents'][1]['contents'][3]['contents'][1]['text']",
    'Rumor Message': "['body']['contents'][1]['contents'][4]['contents'][1]['text']",
    'Scam Message': "['body']['contents'][1]['contents'][5]['contents'][1]['text']"
}
'''Flex json path for AlertMessageFlex'''
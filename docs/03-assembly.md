## 3. Assemble the OWC Express 1M2

Use [OWC’s illustrated manual, sections 2.1–2.3](https://eshop.macsales.com/manuals/owc-express-1m2-support-manual) beside these steps. Keep the enclosure disconnected from power and data. Handle the SSD by its edges.

1. Lay the enclosure upside down. Remove the two exposed case screws if installed. Some kits bag them separately.
2. Slide the bottom tray away from the rubber foot and lift it clear. Identify the M.2 connector and the 2280 retention point. Keep the small drive screw separate from the case screws.
3. Match the notch to the connector. Insert the SSD at a shallow angle until fully seated. Lower it gently. The end cutout should line up with the 2280 mount without bending.
4. Secure with the drive screw until snug. If the board bows or the screw does not line up, stop and reseat it.
5. Leave the Samsung label intact. Check the thermal pad on the lid. Remove only clearly identified disposable protective film per the supplied instructions. If uncertain, check the insert before closing.
6. Align the pad over the SSD, slide the tray and cover together and press gently to establish contact. Refit the case screws. Fit the adhesive rubber foot over the screw recess as illustrated.
7. Connect directly with the supplied USB4 cable to a **rear Thunderbolt port**. The [M6 specifications](https://support.apple.com/en-us/128108) list slower front USB ports. Avoid hubs during testing. Keep the cooling fins exposed.

If the Mac reports an unreadable disk, choose Ignore and identify it in Disk Utility. If absent, check the cable and another rear port. Disconnect before reopening. Do not attempt a firmware update unless Samsung explicitly supports your drive, host and connection method.

### Installed configuration

The bare 2 TB Samsung 990 PRO seated label up at the 2280 post. The OWC Express 1M2 lid had a long purple pad and a smaller blue pad. Leave both pads in place. With the enclosure closed, use the supplied cable directly to a rear port. Run `system_profiler SPThunderboltDataType SPNVMeDataType` and check the enclosure link and SSD separately. Keep raw output private.

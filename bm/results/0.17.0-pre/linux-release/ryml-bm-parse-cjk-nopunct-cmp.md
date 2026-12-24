## parse benchmark: cjk-nopunct

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-cjk-nopunct-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-cjk-nopunct-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: cjk-nopunct

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-cjk-nopunct-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-cjk-nopunct-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-cjk-nopunct: MB/s](./ryml-bm-parse-cjk-nopunct-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-cjk-nopunct-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-cjk-nopunct: CPU time](./ryml-bm-parse-cjk-nopunct-cmp-cpu_time_ms.png)](./ryml-bm-parse-cjk-nopunct-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                  parse benchmark: cjk-nopunct                                  |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  368.30 |  31.56x | 3056.11% |          0.86 |       0.03x |     -96.83% |
| ryml.ievt_noresize  |  378.90 |  32.47x | 3146.95% |          0.84 |       0.03x |     -96.92% |
| ryml.tree           |  367.35 |  31.48x | 3047.92% |          0.86 |       0.03x |     -96.82% |
| libyaml_arena       |  128.85 |  11.04x | 1004.12% |          2.46 |       0.09x |     -90.94% |
| libyaml_arena_reuse |  131.99 |  11.31x | 1031.07% |          2.40 |       0.09x |     -91.16% |
| libfyaml_arena      |    2.02 |   0.17x |  -82.67% |        156.92 |       5.77x |     477.19% |
| yamlcpp_arena       |   11.67 |   1.00x |    0.00% |         27.19 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```


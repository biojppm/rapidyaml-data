## emit benchmark: c2-dense-dquo

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-c2-dense-dquo-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-c2-dense-dquo-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: c2-dense-dquo

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-c2-dense-dquo-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-c2-dense-dquo-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-c2-dense-dquo: MB/s](./ryml-bm-emit-c2-dense-dquo-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-c2-dense-dquo-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-c2-dense-dquo: CPU time](./ryml-bm-emit-c2-dense-dquo-cmp-cpu_time_ms.png)](./ryml-bm-emit-c2-dense-dquo-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                 emit benchmark: c2-dense-dquo                                 |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         |  686.97 |  89.46x |  8845.85% |          0.98 |       0.01x |     -98.88% |
| ryml.tree         | 1023.43 | 133.27x | 13227.24% |          0.66 |       0.01x |     -99.25% |
| fyaml_str_reserve |  222.33 |  28.95x |  2795.17% |          3.02 |       0.03x |     -96.55% |
| fyaml_str         |  223.34 |  29.08x |  2808.40% |          3.00 |       0.03x |     -96.56% |
| fyaml_ostream     |  203.50 |  26.50x |  2549.95% |          3.30 |       0.04x |     -96.23% |
| yamlcpp_          |    7.68 |   1.00x |     0.00% |         87.36 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

